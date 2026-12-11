"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Input } from "@/components/ui/input"
import { Form } from "@/components/patterns"
import { FormField } from "@/components/patterns"
export default function Fixture() {
  const [name, save] = useState("Field Studio")
  const [locale, setLocale] = useState("en-GB")
  return (
    <Composition
      navigation={{
        title: "Settings sections",
        selected: "/gallery/admin/original/settings/settings-form",
        sections: [
          {
            label: "General",
            href: "/gallery/admin/original/settings/settings-form",
          },
          {
            label: "Billing and plans",
            href: "/gallery/admin/original/settings/billing-and-plan-management",
          },
          {
            label: "Connected apps",
            href: "/gallery/admin/original/settings/connected-apps",
          },
          {
            label: "Notifications",
            href: "/gallery/admin/original/settings/notification-preferences",
          },
        ],
      }}
      fields={{
        title: name,
        description: locale,
        children: (
          <Form
            action={async (_, data) => {
              const name = String(data.get("name") ?? "").trim()
              if (!name) return { errors: { name: "Enter a workspace name" } }
              save(name)
              setLocale(String(data.get("locale")))
              return { ok: true, message: "Workspace saved" }
            }}
            submitLabel="Save settings"
          >
            <FormField name="name" label="Workspace name">
              <Input defaultValue={name} />
            </FormField>
            <FormField name="locale" label="Locale">
              <Input defaultValue={locale} />
            </FormField>
          </Form>
        ),
      }}
    />
  )
}
