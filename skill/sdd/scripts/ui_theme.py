"""Typed SDD theme CSS. The shipped profile supplies defaults and their schema."""

from __future__ import annotations

import re
from collections import namedtuple

SCOPES = (":root", ".dark", "@theme")
TYPES = ("color", "font-family", "length", "number", "alignment", "shadow")
KEY = r"--[a-zA-Z_][\w-]*"
DEFINITION = re.compile(r"/\*\s*@sdd-type\s+(" + KEY + r")\s+([\w-]+)\s*\*/")
QUOTED = r'''"(?:\\[\s\S]|[^"\\])*"|'(?:\\[\s\S]|[^'\\])*' '''
QUOTED = QUOTED.strip()
CSS_PART = re.compile(f"({QUOTED})|(/\\*[\\s\\S]*?\\*/)")
ESCAPE = re.compile(r"\\(?:([0-9a-fA-F]{1,6})(?:\r\n|[ \t\r\n\f])?|([^\n\r\f]))")
VAR = re.compile(r"(?<![\w-])var\(\s*(" + KEY + r")\s*\)", re.I)
NUMBER = r"[+-]?(?:\d*\.\d+|\d+)(?:[eE][+-]?\d+)?"
LENGTH = re.compile(NUMBER + r"(?:%|c[q][bhiw]|cqmax|cqmin|ch|cap|em|ex|ic|lh|"
                    r"px|r(?:em|lh|ch|cap|ex|ic)|pt|pc|cm|mm|in|q|[sld]?v(?:h|w|i|b|min|max))", re.I)
ALIGNMENTS = {"left", "right", "center", "start", "end", "justify", "match-parent", "justify-all"}
COLORS = set("""
  aliceblue antiquewhite aqua aquamarine azure beige bisque black blanchedalmond blue
  blueviolet brown burlywood cadetblue chartreuse chocolate coral cornflowerblue cornsilk
  crimson cyan darkblue darkcyan darkgoldenrod darkgray darkgreen darkgrey darkkhaki
  darkmagenta darkolivegreen darkorange darkorchid darkred darksalmon darkseagreen
  darkslateblue darkslategray darkslategrey darkturquoise darkviolet deeppink deepskyblue
  dimgray dimgrey dodgerblue firebrick floralwhite forestgreen fuchsia gainsboro ghostwhite
  gold goldenrod gray green greenyellow grey honeydew hotpink indianred indigo ivory khaki
  lavender lavenderblush lawngreen lemonchiffon lightblue lightcoral lightcyan
  lightgoldenrodyellow lightgray lightgreen lightgrey lightpink lightsalmon lightseagreen
  lightskyblue lightslategray lightslategrey lightsteelblue lightyellow lime limegreen linen
  magenta maroon mediumaquamarine mediumblue mediumorchid mediumpurple mediumseagreen
  mediumslateblue mediumspringgreen mediumturquoise mediumvioletred midnightblue mintcream
  mistyrose moccasin navajowhite navy oldlace olive olivedrab orange orangered orchid
  palegoldenrod palegreen paleturquoise palevioletred papayawhip peachpuff peru pink plum
  powderblue purple rebeccapurple red rosybrown royalblue saddlebrown salmon sandybrown
  seagreen seashell sienna silver skyblue slateblue slategray slategrey snow springgreen
  steelblue tan teal thistle tomato transparent turquoise violet wheat white whitesmoke
  yellow yellowgreen currentcolor accentcolor accentcolortext activetext buttonborder
  buttonface buttontext canvas canvastext field fieldtext graytext highlight highlighttext
  linktext mark marktext selecteditem selecteditemtext visitedtext
""".split())

Block = namedtuple("Block", "start end needs_semicolon")


class ThemeError(ValueError):
    """The supplied CSS is outside the SDD profile format."""


class Theme:
    """Scoped declarations and value types, with the original CSS for lossless migration."""

    def __init__(self, source):
        self.source = source
        self.scopes = {name: {} for name in SCOPES}
        self.types = {}
        self.blocks = {}

    def effective(self, dark=False):
        values = {**self.scopes["@theme"], **self.scopes[":root"]}
        if dark:
            values.update(self.scopes[".dark"])
        return values

    def to_css(self):
        """Serialize a complete model for export or a value edit."""
        first = [f"/* @sdd-type {key} {kind} */" for key, kind in self.types.items()]
        for scope, values in self.scopes.items():
            first.extend(("", f"{scope} {{", *(f"  {k}: {v};" for k, v in values.items()), "}"))
        return "\n".join(first) + "\n"


def css_unescape(text):
    def decode(match):
        if not match[1]:
            return match[2]
        code = int(match[1], 16)
        return chr(code) if 0 < code <= 0x10ffff and not 0xd800 <= code <= 0xdfff else "\ufffd"
    return ESCAPE.sub(decode, text)


def mask_comments(text):
    return CSS_PART.sub(lambda m: re.sub(r"[^\n\r]", " ", m[0]) if m[2] else m[0], text)


def split_css(text, delimiter):
    """Yield the top-level parts and start offsets of a CSS declaration or value."""
    start, depth, quote, pos = 0, 0, "", 0
    while pos < len(text):
        char = text[pos]
        if char == "\\":
            escape = ESCAPE.match(text, pos)
            pos = escape.end() if escape else pos + 2
            continue
        if quote:
            if char == quote:
                quote = ""
        elif char in "'\"":
            quote = char
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth < 0:
                raise ThemeError("unexpected ')'")
        elif depth == 0 and (char == delimiter or delimiter == " " and char.isspace()):
            yield text[start:pos], start
            start = pos + 1
        pos += 1
    if quote or depth:
        raise ThemeError("unclosed string or CSS function")
    yield text[start:], start


def parse_css(source):
    """Read the three profile scopes and type definitions without rewriting their text."""
    theme = Theme(source)
    for part in CSS_PART.finditer(source):
        if part[2] is None or not re.match(r"/\*\s*@sdd-type\b", part[0]):
            continue
        definition = DEFINITION.fullmatch(part[0])
        if not definition:
            raise ThemeError(f"invalid type definition {part[0]}")
        key, kind = definition.groups()
        if kind not in TYPES or key in theme.types:
            raise ThemeError(f"{key}: duplicate or unsupported type {kind}")
        theme.types[key] = kind
    css = mask_comments(source)
    pos = 0
    while css[pos:].strip():
        pos += len(css[pos:]) - len(css[pos:].lstrip())
        hit = re.match(r"(?:[^{};'\"\\]|\\[\s\S])*", css[pos:])
        raw_selector = hit[0]
        scope = css_unescape(raw_selector.strip())
        start = pos + len(raw_selector)
        if scope not in SCOPES or start >= len(css) or css[start] != "{":
            raise ThemeError(f"incompatible theme rule {scope or css[pos:pos + 28]}")
        closing = block_end(css, start + 1)
        if closing is None:
            raise ThemeError(f"{scope}: unclosed block")
        body = css[start + 1:closing]
        for declaration, offset in split_css(body, ";"):
            if not declaration.strip():
                continue
            raw_key, colon, val = declaration.partition(":")
            key = css_unescape(raw_key.strip())
            if not colon or not re.fullmatch(KEY, key):
                raise ThemeError(f"{scope}: incompatible declaration {declaration.strip()}")
            if key in theme.scopes[scope]:
                raise ThemeError(f"{scope} {key}: duplicate declaration")
            value_start = start + 1 + offset + len(raw_key) + 1
            raw_value = source[value_start:value_start + len(val)].strip()
            decoded = css_unescape(mask_comments(raw_value))
            functions = re.sub(QUOTED, '""', decoded)
            if re.search(r"(?<![\w-])(?:url|src)\s*\(", functions, re.I):
                raise ThemeError(f"{scope} {key}: resource URL (url or src) is not allowed")
            if not decoded.strip() or re.search(r"[{};@!\x00-\x08\x0e-\x1f]", functions):
                raise ThemeError(f"{scope} {key}: incompatible value {raw_value}")
            theme.scopes[scope][key] = raw_value
        theme.blocks[scope] = Block(start + 1, closing, bool(body.strip()) and not body.rstrip().endswith(";"))
        pos = closing + 1
    return theme


def block_end(css, start):
    """Find a block's closing brace outside strings and functions."""
    try:
        for part, offset in split_css(css[start:], "}"):
            end = start + offset + len(part)
            return end if end < len(css) else None
    except ThemeError as exc:
        raise ThemeError(f"invalid theme declarations: {exc}") from exc
    return None


def words(text):
    return [word for word, _ in split_css(text, " ") if word]


def parts(text, delimiter):
    return [part.strip() for part, _ in split_css(text, delimiter)]


def math_type(value, *, percentage_type="length"):
    """Validate ordinary CSS numeric calculations and their resulting dimension."""
    tokens = re.compile(f"({NUMBER})([%a-z]+)?|([*/+(),-])|([a-z]+)", re.I)
    items = list(tokens.finditer(value))
    if "".join(re.sub(r"\s+", "", value).split()) != "".join(item[0] for item in items):
        return None
    pos = 0

    def peek():
        return items[pos][0] if pos < len(items) else ""

    def take(expected=None):
        nonlocal pos
        token = peek()
        if not token or expected is not None and token != expected:
            raise ValueError
        pos += 1
        return items[pos - 1]

    def factor():
        token = take()
        if token[1]:
            if token[2] and token[2] != "%" and not LENGTH.fullmatch(token[0]):
                raise ValueError
            if token[2] == "%":
                return percentage_type
            return "length" if token[2] else "number"
        if token[0] == "(":
            result = expression()
            take(")")
            return result
        if token[0] not in ("calc", "min", "max", "clamp"):
            raise ValueError
        take("(")
        args = [expression()]
        while peek() == ",":
            take(",")
            args.append(expression())
        take(")")
        if (len(set(args)) > 1 or token[0] == "calc" and len(args) != 1
                or token[0] == "clamp" and len(args) != 3):
            raise ValueError
        return args[0]

    def product():
        result = factor()
        while peek() in ("*", "/"):
            op = take()[0]
            other = factor()
            if op == "*" and result == "number":
                result = other
            elif other != "number":
                raise ValueError
        return result

    def expression():
        result = product()
        while peek() in ("+", "-"):
            operator = take()
            if (not value[operator.start() - 1].isspace()
                    or not value[operator.end():operator.end() + 1].isspace()
                    or result != product()):
                raise ValueError
        return result

    try:
        result = expression()
        return result if pos == len(items) else None
    except (ValueError, RecursionError):
        return None


def is_number(value):
    return bool(re.fullmatch(NUMBER, value) or value.startswith(("calc(", "min(", "max(", "clamp("))
                and math_type(value) == "number")


def is_length(value, percentage=True):
    return bool((percentage or "%" not in value) and
                (LENGTH.fullmatch(value) or re.fullmatch(NUMBER, value) and float(value) == 0
                 or value.startswith(("calc(", "min(", "max(", "clamp(")) and math_type(value) == "length"))


def is_color_percentage(channel):
    return bool(re.fullmatch(NUMBER + "%", channel) or
                channel.startswith(("calc(", "min(", "max(", "clamp("))
                and math_type(channel, percentage_type="percentage") == "percentage")


COLOR_SPACES = {"srgb", "srgb-linear", "display-p3", "display-p3-linear", "a98-rgb",
                "prophoto-rgb", "rec2020", "xyz", "xyz-d50", "xyz-d65"}


def is_color(value):
    if value in COLORS or re.fullmatch(r"#(?:[0-9a-f]{3,4}|[0-9a-f]{6}|[0-9a-f]{8})", value):
        return True
    call = re.fullmatch(r"([a-z-]+)\((.*)\)", value, re.S)
    if not call:
        return False
    name, body = call.groups()
    if name == "light-dark":
        options = parts(body, ",")
        return len(options) == 2 and all(is_color(option) for option in options)
    if name == "color-mix":
        options = parts(body, ",")
        if len(options) != 3 or not re.fullmatch(
                r"in (?:srgb(?:-linear)?|display-p3(?:-linear)?|a98-rgb|prophoto-rgb|rec2020|xyz(?:-d50|-d65)?|"
                r"lab|oklab|(?:hsl|hwb|lch|oklch)(?: (?:shorter|longer|increasing|decreasing) hue)?)",
                " ".join(options[0].split())):
            return False
        for option in options[1:]:
            channels = words(option)
            if len(channels) == 2 and re.fullmatch(NUMBER + "%", channels[0]):
                channels.reverse()
            if not channels or not is_color(channels[0]) or len(channels) > 2:
                return False
            if len(channels) == 2 and not re.fullmatch(NUMBER + "%", channels[1]):
                return False
        return True
    formats = {
        "rgb": "nnn", "rgba": "nnn", "hsl": "hpp", "hsla": "hpp", "hwb": "hpp",
        "lab": "nnn", "oklab": "nnn", "lch": "nnh", "oklch": "nnh",
        "color": "snnn", "device-cmyk": "nnnn",
    }
    if name not in formats:
        return False
    relative_start = re.match(r"\s*from\s+", body)
    if relative_start:
        relative = parts(body[relative_start.end():], "/")
        channels = words(relative[0])
        if not channels or len(relative) > 2:
            return False
        reference = channels.pop(0)
        if not is_color(reference) or len(channels) != len(formats[name]):
            return False
        names = {
            "rgb": "rgb", "rgba": "rgb", "hsl": "hsl", "hsla": "hsl", "hwb": "hwb",
            "lab": "lab", "oklab": "lab", "lch": "lch", "oklch": "lch", "color": "rgb",
        }.get(name, "")
        if name == "color":
            if channels[0] not in COLOR_SPACES:
                return False
            channels = channels[1:]
        def relative_channel(channel):
            if channel == "alpha" or any(channel == k for k in names):
                return True
            if channel.startswith("calc("):
                channel = re.sub(r"\b(?:" + "|".join([*names, "alpha"]) + r")\b", "1", channel)
                return is_number(channel)
            return channel == "none" or bool(re.fullmatch(NUMBER + r"(?:%|deg|grad|rad|turn)?", channel))
        return all(relative_channel(channel) for channel in channels + relative[1:])
    comma = parts(body, ",")
    if len(comma) > 1:
        if name not in ("rgb", "rgba", "hsl", "hsla") or len(comma) not in (3, 4):
            return False
        channels, alpha = comma[:3], comma[3:]
        if name in ("rgb", "rgba") and len({is_color_percentage(channel) for channel in channels}) != 1:
            return False
    else:
        slash = parts(body, "/")
        if len(slash) > 2:
            return False
        channels, alpha = words(slash[0]), slash[1:]
    if len(channels) != len(formats[name]):
        return False
    def valid_channel(channel, kind):
        if kind == "s":
            return channel in COLOR_SPACES
        if channel == "none":
            return len(comma) == 1
        if kind == "h":
            return bool(re.fullmatch(NUMBER + r"(?:deg|grad|rad|turn)?", channel))
        if kind == "p" and (name not in ("hsl", "hsla") or len(comma) > 1):
            return is_color_percentage(channel)
        return is_number(channel) or is_color_percentage(channel)
    return (all(valid_channel(v, k) for v, k in zip(channels, formats[name]))
            and all(valid_channel(v, "n") for v in alpha))


def is_font(value):
    identifiers = r"(?:-?(?:[a-zA-Z_]|[^\x00-\x7f])[-\w]*(?:\s+|$))+"
    return all(bool(part) and bool(re.fullmatch(QUOTED, part) or re.fullmatch(identifiers, part))
               and part.casefold() not in {"inherit", "initial", "unset", "revert", "revert-layer"}
               for part in parts(value, ","))


def is_shadow(value):
    if value == "none":
        return True
    for layer in parts(value, ","):
        items = words(layer)
        lengths = [part for part in items if is_length(part, percentage=False)]
        other = [part for part in items if part not in lengths]
        if "inset" in other:
            other.remove("inset")
        if not 2 <= len(lengths) <= 4 or len(other) > 1 or (other and not is_color(other[0])):
            return False
        if len(lengths) > 2 and lengths[2].startswith("-") and not lengths[2].startswith("-0"):
            return False
    return True


def valid_value(kind, value):
    if kind == "font-family":
        return is_font(value)
    value = value.lower()
    return {
        "color": is_color, "length": is_length, "number": is_number,
        "alignment": ALIGNMENTS.__contains__, "shadow": is_shadow,
    }[kind](value)


def validation_value(value):
    # Discard comments without joining CSS tokens. Preserve escapes inside
    # quoted family names, which may contain a quote or a comma.
    return "".join(part if match is not None else css_unescape(part)
                   for part, match in quoted_parts(mask_comments(value))).strip()


def quoted_parts(value):
    start = 0
    for match in re.finditer(QUOTED, value):
        yield value[start:match.start()], None
        yield match[0], match
        start = match.end()
    yield value[start:], None


def infer_type(key, raw, types):
    value = validation_value(raw)
    ref = VAR.fullmatch(value)
    if ref and ref[1] in types:
        return types[ref[1]]
    for prefix, kind in (("--shadow-", "shadow"), ("--color-", "color"), ("--font-", "font-family")):
        if key.startswith(prefix):
            return kind
    possible = [kind for kind in TYPES if valid_value(kind, value)]
    if len(possible) == 1:
        return possible[0]
    # Named colors, alignment keywords and box-shadow's none are also legal
    # unquoted font names. Without a known namespace they need a definition.
    return None


def resolve_values(values, types, scope):
    """Substitute references in one effective mode, then validate each value's grammar."""
    resolved, visiting = {}, set()

    def resolve(key, owner):
        if key not in values:
            raise ThemeError(f"{scope} {owner}: missing reference {key}")
        if key in visiting:
            raise ThemeError(f"{scope} {owner}: reference cycle at {key}")
        if key not in resolved:
            visiting.add(key)
            resolved[key] = check(key, values[key])
            visiting.remove(key)
        return resolved[key]

    def check(key, raw):
        value = validation_value(raw)
        ref = VAR.fullmatch(value)
        if ref and ref[1] in values and types[key] != types[ref[1]]:
            raise ThemeError(f"{scope} {key}: {ref[1]} is a {types[ref[1]]}, expected {types[key]}")
        rendered = "".join(part if quote else VAR.sub(lambda m: resolve(m[1], key), part)
                           for part, quote in quoted_parts(value))
        if not valid_value(types[key], rendered):
            raise ThemeError(f"{scope} {key}: expected {types[key]}, found {raw}")
        return rendered

    for key in values:
        resolve(key, key)
    return resolved, check


def validate(theme):
    """Validate effective aliases and every stored declaration in its applicable modes."""
    for dark in (False, True):
        effective = theme.effective(dark)
        _, check = resolve_values(effective, theme.types, ".dark" if dark else ":root")
        for scope in (("@theme", ".dark") if dark else ("@theme", ":root")):
            for key, value in theme.scopes[scope].items():
                if effective.get(key) != value:
                    check(key, value)
    return theme


def assign_types(theme, definitions, legacy):
    for key, kind in theme.types.items():
        if key in definitions and definitions[key] != kind:
            raise ThemeError(f"{key}: cannot change bundled type {definitions[key]} to {kind}")
    theme.types = {**definitions, **theme.types}
    pending = {key: value for scope in theme.scopes.values() for key, value in scope.items()
               if key not in theme.types}
    while pending and legacy:
        guessed = {key: kind for key, value in pending.items()
                   for kind in [infer_type(key, value, theme.types)] if kind}
        if not guessed:
            break
        theme.types.update(guessed)
        pending = {key: value for key, value in pending.items() if key not in guessed}
    if pending:
        raise ThemeError(f"{next(iter(pending))}: declare its theme value type with @sdd-type")


def starter(source):
    """Read defaults, including support for the historical per-file standard fixtures."""
    theme = parse_css(source)
    legacy = not theme.types
    assign_types(theme, {}, legacy=legacy)
    for key in theme.types:
        if not any(key in scope for scope in theme.scopes.values()):
            raise ThemeError(f"{key}: bundled type has no default declaration")
    return validate(theme)


def read(source, defaults, *, migrate=False):
    """Validate a complete theme, or upgrade a legacy one while preserving present values."""
    theme = parse_css(source)
    documented = set(theme.types)
    assign_types(theme, defaults.types, legacy=migrate)
    missing = {scope: {k: v for k, v in values.items() if k not in theme.scopes[scope]}
               for scope, values in defaults.scopes.items()}
    for scope, values in missing.items():
        if values and not migrate:
            raise ThemeError(f"{scope} {next(iter(values))}: missing required declaration")
        theme.scopes[scope].update(values)
    validate(theme)
    if migrate:
        custom = {k: v for k, v in theme.types.items() if k not in defaults.types and k not in documented}
        theme.source = insert_defaults(theme, missing, custom)
    return theme


def insert_defaults(theme, missing, custom):
    result = theme.source
    edits, append = [], []
    for scope, values in missing.items():
        if not values:
            continue
        declarations = "\n".join(f"  {key}: {value};" for key, value in values.items())
        if scope in theme.blocks:
            block = theme.blocks[scope]
            offset = block.end
            if block.needs_semicolon:
                # The last value may end with a comment; the separator can safely follow it.
                declarations = ";\n" + declarations
            else:
                declarations = "\n" + declarations
            edits.append((offset, declarations + "\n"))
        else:
            append.append(f"\n{scope} {{\n{declarations}\n}}\n")
    for offset, text in sorted(edits, reverse=True):
        result = result[:offset] + text + result[offset:]
    return ("".join(f"/* @sdd-type {key} {kind} */\n" for key, kind in custom.items())
            + result + "".join(append))
