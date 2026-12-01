// Sample data for the template pages of the gallery.
export type Customer = {
  id: string
  name: string
  email: string
  plan: string
  spend: string
}

export const customers: Customer[] = [
  {
    id: "c1",
    name: "Acme",
    email: "ops@acme.example",
    plan: "Team",
    spend: "€1,250",
  },
  {
    id: "c2",
    name: "Globex",
    email: "it@globex.example",
    plan: "Business",
    spend: "€4,900",
  },
  {
    id: "c3",
    name: "Initech",
    email: "admin@initech.example",
    plan: "Starter",
    spend: "€120",
  },
  {
    id: "c4",
    name: "Umbrella",
    email: "hq@umbrella.example",
    plan: "Team",
    spend: "€2,010",
  },
]
