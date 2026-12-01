import { Section, Text } from "@/components/layout"
import { ConfirmDialog } from "@/components/patterns"
import { DetailPage } from "@/components/templates"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"

import { deleteProject } from "../../actions"

export default function DetailTemplatePage() {
  return (
    <DetailPage
      title="Acme"
      description="Customer since March."
      breadcrumbs={[
        { title: "Gallery", href: "/gallery" },
        { title: "Customers", href: "/gallery/templates/list" },
        { title: "Acme" },
      ]}
      actions={
        <>
          <Button variant="outline">Edit</Button>
          <ConfirmDialog
            triggerLabel="Delete"
            title="Delete Acme?"
            description="The customer and its invoices are removed. This can't be undone."
            confirmLabel="Delete"
            destructive
            onConfirm={deleteProject}
          />
        </>
      }
      aside={
        <Card>
          <CardHeader>
            <CardTitle>Plan</CardTitle>
            <CardDescription>Billed monthly.</CardDescription>
          </CardHeader>
          <CardContent>
            <Badge variant="secondary">Team</Badge>
          </CardContent>
        </Card>
      }
    >
      <Section title="Overview">
        <Text>Acme uses five seats and has spent €1,250 this year.</Text>
      </Section>
      <Section title="Notes">
        <Text tone="muted">No notes yet.</Text>
      </Section>
    </DetailPage>
  )
}
