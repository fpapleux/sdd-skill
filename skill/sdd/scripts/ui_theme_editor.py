"""The local editor's project binding, revision handling, and HTTP interface."""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import re
import secrets
import stat
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


MAX_REQUEST_BYTES = 2 * 1024 * 1024


class EditorError(Exception):
    def __init__(self, status, code, message):
        super().__init__(message)
        self.status = status
        self.code = code


def changed_path(path):
    return EditorError(409, "conflict", f"The editor's project path changed ({path}). Reopen the editor.")


def identity(info):
    return info.st_dev, info.st_ino


class ProjectFiles:
    """Keep the launch directory identities and open regular files without following aliases."""

    def __init__(self, root):
        self.root = root
        self.directories = {}
        self.bind_directory(root)
        self.bind_directory(root / "specs")

    def label(self, path):
        return path.relative_to(self.root).as_posix()

    def bind_directory(self, path):
        info = path.lstat()
        if not stat.S_ISDIR(info.st_mode) or path.resolve(strict=True) != path:
            raise changed_path(self.label(path))
        self.directories[path] = identity(info)

    def configure(self, folder, theme, editor):
        relative = Path(folder)
        if (relative.is_absolute() or not relative.parts or ".." in relative.parts
                or relative.parts[0].lower() == "specs"):
            raise changed_path("configured UI folder")
        web = self.root / relative
        if web.resolve() != web or self.root not in web.parents:
            raise changed_path("configured UI folder")
        self.theme, self.editor = web / theme, web / editor
        for path in reversed((self.theme.parent, *self.theme.parent.parents)):
            if self.root in path.parents:
                self.bind_directory(path)

    def verify_directories(self):
        for path, expected in self.directories.items():
            info = path.lstat()
            if not stat.S_ISDIR(info.st_mode) or identity(info) != expected:
                raise changed_path(self.label(path))

    def read(self, path):
        label = self.label(path)
        try:
            self.verify_directories()
            expected = path.lstat()
            if not stat.S_ISREG(expected.st_mode):
                raise changed_path(label)
            flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0)
            flags |= getattr(os, "O_NONBLOCK", 0)
            with os.fdopen(os.open(path, flags), "rb") as handle:
                info = os.fstat(handle.fileno())
                if not stat.S_ISREG(info.st_mode) or identity(info) != identity(expected):
                    raise changed_path(label)
                data = handle.read()
            self.verify_directories()
            if identity(path.lstat()) != identity(info):
                raise changed_path(label)
            return data, info
        except OSError as exc:
            raise EditorError(500, "read", f"cannot read {label}: {exc.strerror or exc}") from exc


def payload(theme):
    return {"model": {"scopes": theme.scopes, "types": theme.types}, "css": theme.to_css()}


def request_fields(body, expected):
    if not isinstance(body, dict) or set(body) != set(expected):
        raise EditorError(400, "request", "Unexpected theme request fields.")


def parse_submission(body):
    if (not isinstance(body, dict) or body.get("kind") not in ("edit", "import")
            or not isinstance(body.get("css"), str)):
        raise EditorError(400, "request", "Expected a complete theme CSS submission.")
    return body["kind"], body["css"]


class View:
    def __init__(self, data, info):
        self.accept(data, info)
        self.conflicted = False

    def accept(self, data, info):
        self.data = data
        self.file_id = identity(info)
        self.revision = hashlib.sha256(data).hexdigest()

    def conflict(self):
        self.conflicted = True
        raise EditorError(409, "conflict", "The theme changed on disk. Reload to continue editing.")

    def verify(self, data, info, recovered=False):
        if data != self.data or (identity(info) != self.file_id and not recovered):
            self.conflict()
        if recovered:
            self.file_id = identity(info)


class ThemeSession:
    def __init__(self, files, transaction, parse, write, verify_record):
        self.files = files
        self.path = files.theme
        self.label = files.label(self.path)
        self.transaction = transaction
        self.parse = parse
        self.write = write
        self.verify_record = verify_record
        self.views = {}
        data, info = files.read(self.path)
        self.launch_id = identity(info)
        self.parse(data, self.label)
        self.page, _ = files.read(files.editor)

    def load(self):
        with self.transaction() as recovered:
            self.verify_record()
            data, info = self.files.read(self.path)
            if not self.views and identity(info) != self.launch_id and not recovered:
                raise changed_path(self.label)
            theme = self.parse(data, self.label)
            view_id, view = secrets.token_urlsafe(24), View(data, info)
            self.views[view_id] = view
            return {"view": view_id, "revision": view.revision, **payload(theme)}

    def validate(self, body):
        kind, css = parse_submission(body)
        expected = ("kind", "css", "changes") if kind == "edit" else ("kind", "css")
        request_fields(body, expected)
        with self.transaction():
            self.verify_record()
            self.files.read(self.path)
        theme = self.parse(css, "draft" if kind == "edit" else "uploaded CSS")
        if kind == "edit":
            changes = body["changes"]
            if not isinstance(changes, list) or not changes:
                raise EditorError(400, "request", "Expected an edited theme field.")
            for field in changes:
                request_fields(field, ("scope", "key", "value"))
                scope, key, value = field["scope"], field["key"], field["value"]
                if not all(isinstance(part, str) for part in (scope, key, value)):
                    raise EditorError(400, "request", "Expected a scope, key and CSS value.")
                values = theme.scopes.get(scope, {})
                if key not in values or values[key] != value.strip():
                    raise EditorError(422, "invalid", f"Expected one CSS value for {key} in {scope}.")
        return payload(theme)

    def save(self, body):
        kind, css = parse_submission(body)
        request_fields(body, ("kind", "css", "view", "revision"))
        if not isinstance(body["view"], str) or not isinstance(body["revision"], str):
            raise EditorError(400, "request", "Expected a view and revision.")
        view = self.views.get(body["view"])
        if view is None:
            raise EditorError(409, "conflict", "Reload to start a new theme view.")
        if view.conflicted or body["revision"] != view.revision:
            view.conflict()
        theme = self.parse(css, "draft" if kind == "edit" else "uploaded CSS")
        try:
            with self.transaction() as recovered:
                self.verify_record()
                data, info = self.files.read(self.path)
                view.verify(data, info, recovered)
                if kind == "import":
                    current = self.parse(data, self.label)
                    if theme.scopes == current.scopes and theme.types == current.types:
                        return {"revision": view.revision, "outcome": "already matched"}
                if not info.st_mode & 0o222 or not os.access(self.path, os.W_OK):
                    raise EditorError(500, "write", f"{self.label} is not writable.")

                def before_replace():
                    self.verify_record()
                    view.verify(*self.files.read(self.path))

                next_data = theme.to_css().encode("utf-8")
                try:
                    replacement = self.write(self.path, next_data, before_replace=before_replace)
                    view.accept(next_data, replacement)
                except OSError as exc:
                    raise EditorError(500, "write", f"could not save {self.label}: {exc.strerror or exc}") from exc
        except EditorError as exc:
            if exc.status == 409:
                view.conflicted = True
            raise
        return {"revision": view.revision, "outcome": "saved"}


class ThemeServer(HTTPServer):
    def __init__(self, session):
        self.session = session
        self.secret = secrets.token_urlsafe(32)
        super().__init__(("127.0.0.1", 0), ThemeHandler)
        host, port = self.server_address
        self.host = f"{host}:{port}"
        self.origin = f"http://{self.host}"
        hashes = [base64.b64encode(hashlib.sha256(script).digest()).decode("ascii")
                  for script in re.findall(rb"<script>(.*?)</script>", session.page, flags=re.S)]
        scripts = " ".join(f"'sha256-{digest}'" for digest in hashes) or "'none'"
        self.policy = (f"default-src 'none'; script-src {scripts}; style-src 'unsafe-inline'; "
                       "connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")


class ThemeHandler(BaseHTTPRequestHandler):
    server_version = "SDD"
    sys_version = ""

    def log_message(self, format, *args):
        return  # Authorization and submitted CSS stay out of request logs.

    def setup(self):
        self.request.settimeout(10)
        super().setup()

    def respond(self, status, body, content_type="application/json; charset=utf-8"):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", self.server.policy)
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def json(self, status, body):
        self.respond(status, json.dumps(body, ensure_ascii=True).encode("ascii"))

    def send_error(self, code, message=None, explain=None):
        self.json(code, {"error": "request", "message": "Unsupported theme editor request."})

    def request_body(self):
        try:
            lengths = self.headers.get_all("Content-Length", [])
            if len(lengths) != 1 or self.headers.get("Transfer-Encoding") is not None:
                raise ValueError()
            size = int(lengths[0])
            if not 0 < size <= MAX_REQUEST_BYTES or self.headers.get_content_type() != "application/json":
                raise ValueError()
            return json.loads(self.rfile.read(size).decode("utf-8"))
        except (ValueError, RecursionError, TimeoutError) as exc:
            raise EditorError(400, "request", "Expected a JSON theme submission.") from exc

    def authorize(self, write):
        error = EditorError(403, "authorization", "This request is outside the authorized editor session.")
        if self.headers.get_all("Host") != [self.server.host]:
            raise error
        origin = self.headers.get_all("Origin", [])
        if write and origin != [self.server.origin]:
            raise error
        if not write and origin and origin != [self.server.origin]:
            raise error
        if self.path != "/" or write:
            token = self.headers.get_all("Authorization", [])
            expected = f"Bearer {self.server.secret}"
            if len(token) != 1 or not hmac.compare_digest(token[0].encode("latin-1"), expected.encode("ascii")):
                raise error

    def route(self, write):
        try:
            self.authorize(write)
            session = self.server.session
            if not write and self.path == "/":
                self.respond(200, session.page, "text/html; charset=utf-8")
            elif not write and self.path == "/api/theme":
                self.json(200, session.load())
            elif write and self.path == "/api/validate":
                self.json(200, session.validate(self.request_body()))
            elif write and self.path == "/api/save":
                self.json(200, session.save(self.request_body()))
            else:
                self.send_error(404)
        except EditorError as exc:
            message = str(exc).replace(self.server.secret, "[redacted]")
            self.json(exc.status, {"error": exc.code, "message": message})

    def do_GET(self):
        self.route(write=False)

    def do_POST(self):
        self.route(write=True)
