import NextLink from "next/link"

import { Form, FormField } from "@/components/patterns"
import { FormPage } from "@/components/templates"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Textarea } from "@/components/ui/textarea"

import { saveProfile } from "../../actions"

export default function FormTemplatePage() {
  return (
    <FormPage
      title="New customer"
      description="Add a customer to bill."
      breadcrumbs={[
        { title: "Gallery", href: "/gallery" },
        { title: "New customer" },
      ]}
    >
      <Form
        action={saveProfile}
        submitLabel="Create customer"
        secondaryAction={
          <Button
            variant="outline"
            render={<NextLink href="/gallery" />}
            nativeButton={false}
          >
            Cancel
          </Button>
        }
      >
        <FormField name="name" label="Name">
          <Input placeholder="Acme" />
        </FormField>
        <FormField name="email" label="Billing email">
          <Input type="email" placeholder="billing@example.com" />
        </FormField>
        <FormField
          name="notes"
          label="Notes"
          description="Only your team sees them."
        >
          <Textarea />
        </FormField>
      </Form>
    </FormPage>
  )
}
