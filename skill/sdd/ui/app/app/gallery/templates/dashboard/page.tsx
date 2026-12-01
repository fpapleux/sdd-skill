import { Grid, Section } from "@/components/layout"
import { DataTable, type Column } from "@/components/patterns"
import { DashboardPage } from "@/components/templates"
import { Button } from "@/components/ui/button"

import { customers, type Customer } from "../data"
import { VisitsChart } from "./visits-chart"

const columns: Column<Customer>[] = [
  { key: "name", header: "Customer" },
  { key: "plan", header: "Plan" },
  { key: "spend", header: "Spend", align: "end" },
]

export default function DashboardTemplatePage() {
  return (
    <DashboardPage
      title="Dashboard"
      description="This month at a glance."
      actions={<Button variant="outline">Export</Button>}
      stats={[
        { label: "Revenue", value: "€48,200", change: "+12%" },
        { label: "Customers", value: "1,204", change: "+3%" },
        { label: "Open invoices", value: "37" },
        { label: "Churn", value: "1.8%", change: "-0.4%" },
      ]}
    >
      <Grid columns="two" gap="lg">
        <Section title="Visits" description="Last six months.">
          <VisitsChart />
        </Section>
        <Section title="Top customers">
          <DataTable
            columns={columns}
            rows={customers}
            rowKey={(row) => row.id}
            empty={{ title: "No customers yet" }}
          />
        </Section>
      </Grid>
    </DashboardPage>
  )
}
