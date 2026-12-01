import { Text, TextLink } from "@/components/layout"
import { Form, FormField } from "@/components/patterns"
import { AuthPage } from "@/components/templates"
import { Input } from "@/components/ui/input"

import { signIn } from "../../actions"

export default function AuthTemplatePage() {
  return (
    <AuthPage
      title="Sign in"
      description="Welcome back."
      footer={
        <Text size="sm" tone="muted">
          No account yet? <TextLink href="/gallery">Create one</TextLink>
        </Text>
      }
    >
      <Form action={signIn} submitLabel="Sign in">
        <FormField name="email" label="Email">
          <Input type="email" autoComplete="email" />
        </FormField>
        <FormField name="password" label="Password">
          <Input type="password" autoComplete="current-password" />
        </FormField>
      </Form>
    </AuthPage>
  )
}
