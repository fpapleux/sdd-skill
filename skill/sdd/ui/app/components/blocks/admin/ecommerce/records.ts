export type Order = {
  id: string
  customer: string
  customerId: string
  stage: string
  source: string
  date: string
  total: number
  href: string
}
export type Customer = {
  id: string
  name: string
  email: string
  phone: string
  segment: string
  address: string
  orders: number
  spend: number
  latest: string
  href: string
}
export type Shipment = {
  id: string
  stage: string
  service: string
  carrier: string
  date: string
  eta: string
  origin: string
  destination: string
  hub: string
  update: string
  href: string
}
export type ProductChoice = {
  sku: string
  name: string
  price: number
  stock: number
}
export type LineItem = ProductChoice & { quantity: number }
export const money = (n: number) =>
  new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(
    n
  )
