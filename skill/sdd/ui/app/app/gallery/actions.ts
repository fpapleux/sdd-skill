"use server"

import type { FormState } from "@/components/patterns"

/** Sample form action for the gallery: checks the fields, saves nothing. */
export async function saveProfile(
  _state: FormState,
  formData: FormData
): Promise<FormState> {
  const name = String(formData.get("name") ?? "").trim()
  const email = String(formData.get("email") ?? "").trim()
  const errors: Record<string, string> = {}
  if (!name) errors.name = "Enter a name."
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email))
    errors.email = "Enter an email address like name@example.com."
  if (Object.keys(errors).length > 0) {
    return { ok: false, errors, message: "Check the highlighted fields." }
  }
  return { ok: true, message: "Profile saved." }
}

/** Sample confirmed action for the gallery: deletes nothing. */
export async function deleteProject(): Promise<string> {
  return "Project deleted."
}

/** Sample sign-in action for the gallery: checks the fields, signs in nobody. */
export async function signIn(
  _state: FormState,
  formData: FormData
): Promise<FormState> {
  const errors: Record<string, string> = {}
  if (!String(formData.get("email") ?? "").includes("@"))
    errors.email = "Enter your email address."
  if (!String(formData.get("password") ?? ""))
    errors.password = "Enter your password."
  if (Object.keys(errors).length > 0) return { ok: false, errors }
  return { ok: true, message: "Signed in." }
}
