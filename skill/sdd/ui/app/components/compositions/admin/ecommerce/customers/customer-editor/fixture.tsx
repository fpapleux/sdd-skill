"use client"
import { Composition } from "./index"
import { customers } from "@/components/compositions/admin/ecommerce/commerce-data"
import { useState } from "react"

export default function Fixture({ record }: { record?: string }) {
  const customer = customers.find((c) => c.id === record) ?? customers[0]
  const [offers, setOffers] = useState(true)
  const [addresses, setAddresses] = useState([
    { id: "home", address: customer.address },
  ])
  const [methods, setMethods] = useState([
    { id: "m1", brand: "Visa", last4: "4242", primary: true },
    { id: "m2", brand: "Mastercard", last4: "8821", primary: false },
  ])
  const [receipt, setReceipt] = useState("")
  return (
    <Composition
      submitLabel="Save customer"
      action={async (_, data) => {
        const name = String(data.get("name") ?? "").trim()
        const email = String(data.get("email") ?? "")
        if (!name || !/^\S+@\S+\.\S+$/.test(email))
          return {
            errors: {
              ...(!name ? { name: "Enter a name" } : {}),
              ...(!/^\S+@\S+\.\S+$/.test(email)
                ? { email: "Enter a valid email" }
                : {}),
            },
          }
        setReceipt(
          "Saved " +
            name +
            " · " +
            email +
            " · " +
            addresses.length +
            " shipping addresses"
        )
        return { ok: true, message: "Customer updated" }
      }}
      receipt={receipt}
      account={{ customer: customer, offers: offers, onOffers: setOffers }}
      addresses={{
        billing: customer.address,
        addresses: addresses,
        onAdd: () =>
          setAddresses((v) => [...v, { id: crypto.randomUUID(), address: "" }]),
        onRemove: (id) => setAddresses((v) => v.filter((a) => a.id !== id)),
      }}
      payment={{
        methods: methods,
        onDefault: (id) =>
          setMethods((v) => v.map((m) => ({ ...m, primary: m.id === id }))),
        onRemove: (id) =>
          setMethods((v) => {
            const next = v.filter((m) => m.id !== id)
            return next.some((m) => m.primary)
              ? next
              : next.map((m, i) => ({ ...m, primary: i === 0 }))
          }),
      }}
    />
  )
}
