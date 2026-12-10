"use client"
import { useSyncExternalStore, useMemo } from "react"
import type { Product } from "@/components/blocks/admin/ecommerce/products/types"
import type { Variant } from "@/components/blocks/admin/ecommerce/products/product-variant-editor"
import type { Pricing } from "@/components/blocks/admin/ecommerce/products/product-pricing-form"
import { root, usePreview } from "./preview"

export const seed: Product[] = [
  {
    id: "folio",
    name: "Field folio",
    sku: "FF-104",
    category: "Stationery",
    channel: "Retail",
    quantity: 38,
    price: 29,
    location: "North studio",
    variants: 3,
    sales: 129,
    active: true,
  },
  {
    id: "tray",
    name: "Studio tray",
    sku: "ST-203",
    category: "Storage",
    channel: "Wholesale",
    quantity: 12,
    price: 42,
    location: "West depot",
    variants: 2,
    sales: 64,
    active: true,
  },
  {
    id: "lamp",
    name: "Reading lamp",
    sku: "RL-207",
    category: "Lighting",
    channel: "Retail",
    quantity: 0,
    price: 86,
    location: "North studio",
    variants: 2,
    sales: 31,
    active: false,
  },
].map((p) => ({
  ...p,
  currency: "USD",
  href: root + "/product-detail/product-information-and-stock?product=" + p.id,
  image: "/admin-products/" + p.id + ".png",
}))

export type ProductDraft = {
  name: string
  sku: string
  media: string
  stock: boolean
  pricing: Pricing
  variants: Variant[]
}

const finishes: Record<string, [string, number][]> = {
  folio: [
    ["Moss", 18],
    ["Clay", 12],
    ["Ocean", 8],
  ],
  tray: [
    ["Natural", 7],
    ["Charcoal", 5],
  ],
  lamp: [
    ["Brass", 0],
    ["Graphite", 0],
  ],
}
export function initialDraft(p: Product): ProductDraft {
  return {
    name: p.name,
    sku: p.sku,
    media: p.id,
    stock: p.quantity > 0,
    pricing: { price: String(p.price), discount: "", currency: p.currency },
    variants: finishes[p.id].map(([value, quantity]) => ({
      id: p.id + "-" + value,
      option: "Finish",
      value,
      price: String(p.price),
      quantity: String(quantity),
    })),
  }
}

type Edits = Record<string, { saved?: ProductDraft; draft?: ProductDraft }>
const editKey = "sdd-admin-gallery-product-edits-v1"
function subscribeToEdits(callback: () => void) {
  window.addEventListener(editKey, callback)
  return () => window.removeEventListener(editKey, callback)
}
function readEdits() {
  return sessionStorage.getItem(editKey) ?? "{}"
}
export function saveDemoProduct(
  id: string,
  value: ProductDraft,
  draft: boolean
) {
  const edits: Edits = JSON.parse(readEdits())
  edits[id] = draft ? { ...edits[id], draft: value } : { saved: value }
  sessionStorage.setItem(editKey, JSON.stringify(edits))
  window.dispatchEvent(new Event(editKey))
}
export function useDemoCatalog() {
  const snapshot = useSyncExternalStore(subscribeToEdits, readEdits, () => "{}")
  return useMemo(() => {
    const edits: Edits = JSON.parse(snapshot)
    return seed.map((p) => {
      const entry = edits[p.id]
      const saved = entry?.saved
      const media = saved && seed.find((item) => item.id === saved.media)
      return {
        ...p,
        ...(saved && {
          name: saved.name,
          sku: saved.sku,
          price: Number(saved.pricing.price),
          currency: saved.pricing.currency,
          image: media?.image ?? p.image,
          quantity: saved.variants.reduce(
            (total, row) => total + Number(row.quantity),
            0
          ),
          variants: saved.variants.length,
        }),
        editor: entry?.draft ?? saved ?? initialDraft(p),
      }
    })
  }, [snapshot])
}
export function useDemoProduct() {
  const { productId } = usePreview()
  const catalog = useDemoCatalog()
  return catalog.find((row) => row.id === productId) ?? catalog[0]
}
