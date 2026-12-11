"use client"
import Link from "next/link"
import { Form, FormField, type FormAction } from "@/components/patterns"
import { Input } from "@/components/ui/input"
export function AccountAccessCard({
  mode,
  action,
  links,
  feedback,
}: {
  mode: "sign-in" | "register" | "recover"
  action: FormAction
  links: { label: string; href: string }[]
  feedback?: string
}) {
  const submit = {
    "sign-in": "Sign in",
    register: "Create account",
    recover: "Send recovery link",
  }[mode]
  return (
    <div data-block="shared/account-access-card" className="grid gap-4">
      <Form action={action} submitLabel={submit}>
        {mode === "register" && (
          <FormField name="displayName" label="Display name">
            <Input autoComplete="name" required />
          </FormField>
        )}
        <FormField name="email" label="Email address">
          <Input type="email" autoComplete="email" required />
        </FormField>
        {mode !== "recover" && (
          <FormField name="password" label="Password">
            <Input
              type="password"
              autoComplete={
                mode === "register" ? "new-password" : "current-password"
              }
              required
            />
          </FormField>
        )}
      </Form>
      {feedback && <p role="status">{feedback}</p>}
      <nav aria-label="Account options" className="flex flex-wrap gap-4">
        {links.map((link) => (
          <Link className="text-sm underline" key={link.href} href={link.href}>
            {link.label}
          </Link>
        ))}
      </nav>
    </div>
  )
}
