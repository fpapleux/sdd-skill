import * as React from "react"

import {
  Grid,
  Heading,
  Section,
  Stack,
  Text,
  TextLink,
} from "@/components/layout"
import {
  ConfirmDialog,
  DataState,
  DataTable,
  Form,
  FormField,
  type Column,
} from "@/components/patterns"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Checkbox } from "@/components/ui/checkbox"
import { Input } from "@/components/ui/input"

import { deleteProject, saveProfile } from "../actions"
import { Demo } from "./demo"

type Invoice = { id: string; customer: string; status: string; total: string }

const invoices: Invoice[] = [
  { id: "INV-001", customer: "Acme", status: "Paid", total: "€250.00" },
  { id: "INV-002", customer: "Globex", status: "Pending", total: "€1,200.00" },
  { id: "INV-003", customer: "Initech", status: "Overdue", total: "€90.00" },
]

const columns: Column<Invoice>[] = [
  { key: "id", header: "Invoice" },
  { key: "customer", header: "Customer" },
  {
    key: "status",
    header: "Status",
    cell: (row) => (
      <Badge variant={row.status === "Overdue" ? "destructive" : "secondary"}>
        {row.status}
      </Badge>
    ),
  },
  { key: "total", header: "Total", align: "end" },
]

const empty = {
  title: "No invoices yet",
  description: "Invoices appear here once you bill a customer.",
}

export function PatternDemos() {
  return (
    <>
      <Demo name="Form and FormField" use="The one way to build a form.">
        <Form action={saveProfile} submitLabel="Save profile">
          <FormField name="name" label="Name">
            <Input placeholder="Ada Lovelace" />
          </FormField>
          <FormField
            name="email"
            label="Email"
            description="We never share it."
          >
            <Input type="email" placeholder="name@example.com" />
          </FormField>
          <FormField
            name="updates"
            label="Send me product updates"
            orientation="horizontal"
          >
            <Checkbox />
          </FormField>
        </Form>
      </Demo>
      <Demo name="ConfirmDialog" use="The one way to confirm an action.">
        <Stack direction="row" gap="sm">
          <ConfirmDialog
            triggerLabel="Delete project"
            title="Delete this project?"
            description="Its pages and files are removed. This can't be undone."
            confirmLabel="Delete"
            destructive
            onConfirm={deleteProject}
          />
        </Stack>
      </Demo>
      <Demo name="DataTable" use="The one way to show tabular data.">
        <DataTable
          columns={columns}
          rows={invoices}
          rowKey={(row) => row.id}
          empty={empty}
        />
      </Demo>
      <Demo name="DataTable states" use="Loading, empty and error.">
        <DataTable
          columns={columns}
          rows={[]}
          rowKey={(row) => row.id}
          status="loading"
          empty={empty}
        />
        <DataTable
          columns={columns}
          rows={[]}
          rowKey={(row) => row.id}
          empty={empty}
        />
        <DataTable
          columns={columns}
          rows={[]}
          rowKey={(row) => row.id}
          status="error"
          empty={empty}
          error={{
            description: "The invoices could not be loaded.",
            action: (
              <Button variant="outline" size="sm">
                Try again
              </Button>
            ),
          }}
        />
      </Demo>
      <Demo
        name="DataState"
        use="States for any data view: cards, charts, lists."
      >
        <DataState
          status="empty"
          empty={{
            title: "No projects",
            description: "Create a project to get started.",
            action: <Button size="sm">New project</Button>,
          }}
        />
      </Demo>
    </>
  )
}

export function LayoutDemos() {
  return (
    <>
      <Demo
        name="Heading"
        use="Named steps: display, title, heading, subheading."
      >
        <Heading level="display" as="h3">
          Display
        </Heading>
        <Heading level="title" as="h3">
          Title
        </Heading>
        <Heading level="heading" as="h3">
          Heading
        </Heading>
        <Heading level="subheading">Subheading</Heading>
      </Demo>
      <Demo name="Text and TextLink" use="Named sizes, tones and weights.">
        <Text size="lg">Large text for introductions.</Text>
        <Text>Medium text, the default for body copy.</Text>
        <Text size="sm" tone="muted">
          Small muted text for help and metadata.
        </Text>
        <Text tone="destructive" weight="medium">
          Destructive text for a problem.
        </Text>
        <Text>
          A <TextLink href="/gallery">link inside text</TextLink>.
        </Text>
      </Demo>
      <Demo name="Stack" use="A column or a wrapping row, gap sm, md or lg.">
        <Stack direction="row" gap="sm">
          <Badge variant="outline">sm</Badge>
          <Badge variant="outline">gap</Badge>
        </Stack>
        <Stack direction="row" gap="lg">
          <Badge variant="outline">lg</Badge>
          <Badge variant="outline">gap</Badge>
        </Stack>
      </Demo>
      <Demo
        name="Grid"
        use="Named column sets: two, three, four, cards, main-aside, aside-main."
      >
        <Grid columns="three" gap="sm">
          <Badge variant="secondary">One</Badge>
          <Badge variant="secondary">Two</Badge>
          <Badge variant="secondary">Three</Badge>
        </Grid>
      </Demo>
      <Demo name="Section" use="A titled part of a page with optional actions.">
        <Section
          title="Members"
          description="People with access."
          actions={<Button size="sm">Invite</Button>}
        >
          <Text tone="muted">Section content.</Text>
        </Section>
      </Demo>
      <Demo name="Page" use="Every template's frame: narrow, default or wide.">
        <Text tone="muted">
          Templates set the width. This gallery uses the default width.
        </Text>
      </Demo>
    </>
  )
}
