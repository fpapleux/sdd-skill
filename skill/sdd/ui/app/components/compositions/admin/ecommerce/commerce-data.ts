import {
  type Order,
  type Customer,
  type Shipment,
  type ProductChoice,
  type LineItem,
} from "@/components/blocks/admin/ecommerce/records"

const route = (section: string, option: string, id: string) =>
  "/gallery/admin/ecommerce/" +
  section +
  "/" +
  option +
  "?record=" +
  encodeURIComponent(id)
export const stages = ["Received", "Packing", "Shipped"]
export const shipmentStages = [
  "Created",
  "Confirmed",
  "In transit",
  "Delivered",
]
export const products: ProductChoice[] = [
  { sku: "FL-002", name: "Field folio", price: 32, stock: 24 },
  { sku: "PN-104", name: "Contour pen", price: 18, stock: 41 },
  { sku: "LP-028", name: "Reading lamp", price: 96, stock: 7 },
]
export const customers: Customer[] = [
  {
    id: "C-140",
    name: "Mara Chen",
    email: "mara@example.test",
    phone: "+1 202 555 0134",
    segment: "Studio",
    address: "44 River Walk, Hudson",
    orders: 12,
    spend: 1350,
    latest: "2026-03-16",
  },
  {
    id: "C-141",
    name: "Ellis Reed",
    email: "ellis@example.test",
    phone: "+1 202 555 0171",
    segment: "Retail",
    address: "12 Cedar St, Raleigh",
    orders: 3,
    spend: 248,
    latest: "2026-03-14",
  },
  {
    id: "C-142",
    name: "Noor Vale",
    email: "noor@example.test",
    phone: "+1 202 555 0175",
    segment: "Studio",
    address: "7 Orchard St, Portland",
    orders: 8,
    spend: 920,
    latest: "2026-03-12",
  },
].map((c) => ({ ...c, href: route("customers", "customer-record", c.id) }))
export const orders: Order[] = Array.from({ length: 7 }, (_, i) => {
  const customer = customers[i % customers.length]
  const id = "SO-" + (8142 - i)
  return {
    id,
    customer: customer.name,
    customerId: customer.id,
    stage: stages[i % 3],
    source: i % 2 ? "Retail" : "Online",
    date: "2026-03-" + (16 - i),
    total: products[i % 3].price * (i + 1),
    href: route("orders", "sales-order-detail", id),
  }
})
export const orderLines = (o: Order): LineItem[] => {
  const index = orders.findIndex((r) => r.id === o.id)
  return [{ ...products[index % 3], quantity: index + 1 }]
}
export const shipments: Shipment[] = orders.map((o, i) => {
  const id = "SH-" + (470 - i)
  return {
    id,
    stage: shipmentStages[i % 4],
    service: i % 2 ? "Express" : "Ground",
    carrier: i % 2 ? "Parcel Air" : "River Freight",
    date: o.date,
    eta: "Mar " + (19 + i),
    origin: "Brooklyn",
    destination: customers[i % 3].address,
    hub: i % 2 ? "Albany" : "Hudson",
    update: [
      "Label purchased",
      "Collected at origin",
      "Departed sorting hub",
      "Signed for at destination",
    ][i % 4],
    href: route("shipments", "shipment-tracking-detail", id),
  }
})
export const events = [
  {
    id: "evt-2",
    title: "Parcel collected",
    context: "Ellis · Hudson studio",
    iso: "2026-03-16T14:30:00Z",
    time: "16 Mar · 14:30 UTC",
  },
  {
    id: "evt-1",
    title: "Shipping label created",
    context: "Mara · Brooklyn workshop",
    iso: "2026-03-16T09:10:00Z",
    time: "16 Mar · 09:10 UTC",
  },
]
export const metrics = [
  {
    label: "Net revenue",
    value: "$18,420",
    comparison: "+8.4% vs prior month",
  },
  { label: "Orders", value: "186", comparison: "+12 orders vs prior month" },
  {
    label: "Average order",
    value: "$99.03",
    comparison: "+2.1% vs prior month",
  },
]
export const periods = [
  {
    name: "This month",
    points: [
      { label: "W1", current: 3700, previous: 3200 },
      { label: "W2", current: 4800, previous: 4100 },
      { label: "W3", current: 4520, previous: 4200 },
      { label: "W4", current: 5400, previous: 5500 },
    ],
  },
  {
    name: "This week",
    points: [
      { label: "Mon", current: 1200, previous: 1100 },
      { label: "Tue", current: 980, previous: 870 },
      { label: "Wed", current: 1370, previous: 1110 },
    ],
  },
]
