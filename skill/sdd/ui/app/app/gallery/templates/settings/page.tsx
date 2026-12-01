import { Form, FormField } from "@/components/patterns"
import { SettingsPage } from "@/components/templates"
import { Input } from "@/components/ui/input"
import { Switch } from "@/components/ui/switch"

import { saveProfile } from "../../actions"

export default function SettingsTemplatePage() {
  return (
    <SettingsPage
      title="Settings"
      description="Manage your account."
      groups={[
        {
          id: "profile",
          title: "Profile",
          description: "How others see you.",
          content: (
            <Form action={saveProfile} submitLabel="Save profile">
              <FormField name="name" label="Name">
                <Input />
              </FormField>
              <FormField name="email" label="Email">
                <Input type="email" />
              </FormField>
            </Form>
          ),
        },
        {
          id: "notifications",
          title: "Notifications",
          description: "What we email you about.",
          content: (
            <Form action={saveProfile} submitLabel="Save notifications">
              <FormField
                name="digest"
                label="Weekly digest"
                orientation="horizontal"
              >
                <Switch />
              </FormField>
              <FormField
                name="mentions"
                label="Mentions"
                orientation="horizontal"
              >
                <Switch />
              </FormField>
            </Form>
          ),
        },
      ]}
    />
  )
}
