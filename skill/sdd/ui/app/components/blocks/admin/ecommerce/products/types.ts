export interface Product {
  id: string
  name: string
  href: string
  image: string
  sku: string
  category: string
  channel: string
  price: number
  currency: string
  quantity: number
  active: boolean
  location: string
  variants: number
  sales: number
}
export interface ProductFilters {
  query: string
  availability: string
  category: string
  maxPrice: string
  channel: string
  sort: string
}
export const initialFilters: ProductFilters = {
  query: "",
  availability: "All",
  category: "All",
  maxPrice: "",
  channel: "All",
  sort: "Name",
}
export function filterProducts(rows: Product[], filters: ProductFilters) {
  return rows.filter(
    (row) =>
      (row.name + " " + row.sku)
        .toLowerCase()
        .includes(filters.query.toLowerCase()) &&
      (filters.availability === "All" ||
        (filters.availability === "In stock"
          ? row.quantity > 0
          : row.quantity === 0)) &&
      (filters.category === "All" || row.category === filters.category) &&
      (filters.channel === "All" || row.channel === filters.channel) &&
      (!filters.maxPrice || row.price <= Number(filters.maxPrice))
  )
}
export function matchProducts(rows: Product[], filters: ProductFilters) {
  return filterProducts(rows, filters).sort((a, b) =>
    filters.sort === "Price"
      ? a.price - b.price
      : filters.sort === "Stock"
        ? a.quantity - b.quantity
        : a.name.localeCompare(b.name)
  )
}
export function money(value: number, currency: string) {
  return new Intl.NumberFormat("en-US", { style: "currency", currency }).format(
    value
  )
}
