import { PlusIcon, SearchIcon } from "lucide-react"

import { DataTable, type Column } from "@/components/patterns"
import { ListPage } from "@/components/templates"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import {
  InputGroup,
  InputGroupAddon,
  InputGroupInput,
} from "@/components/ui/input-group"

import { customers, type Customer } from "../data"

const columns: Column<Customer>[] = [
  { key: "name", header: "Name" },
  { key: "email", header: "Email" },
  {
    key: "plan",
    header: "Plan",
    cell: (row) => <Badge variant="secondary">{row.plan}</Badge>,
  },
  { key: "spend", header: "Spend", align: "end" },
]

export default function ListTemplatePage() {
  return (
    <ListPage
      title="Customers"
      description="Everyone with an active account."
      breadcrumbs={[
        { title: "Gallery", href: "/gallery" },
        { title: "Customers" },
      ]}
      actions={
        <Button>
          <PlusIcon data-icon="inline-start" />
          Add customer
        </Button>
      }
      toolbar={
        <InputGroup>
          <InputGroupInput placeholder="Search customers" />
          <InputGroupAddon>
            <SearchIcon />
          </InputGroupAddon>
        </InputGroup>
      }
    >
      <DataTable
        columns={columns}
        rows={customers}
        rowKey={(row) => row.id}
        empty={{
          title: "No customers yet",
          description: "Add your first customer.",
        }}
      />
    </ListPage>
  )
}
