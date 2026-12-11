"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Input } from "@/components/ui/input"
import { Choice } from "@/components/blocks/admin/surfaces"
import { Stack } from "@/components/layout"
import { FormField } from "@/components/patterns"
export default function Fixture() {
  const [name, setName] = useState("Studio"),
    [price, setPrice] = useState("240"),
    [cover, setCover] = useState("Field atlas"),
    [interval, setInterval] = useState("Month")
  return (
    <Composition
      form={{
        submitLabel: "Save plan",
        action: async () => {
          if (!name.trim() || Number(price) <= 0 || !price)
            return {
              ok: false,
              errors: {
                ...(!name.trim() ? { name: "Enter a plan name" } : {}),
                ...(!price || Number(price) <= 0
                  ? { price: "Enter a positive price" }
                  : {}),
              },
            }
          return {
            ok: true,
            message:
              "Saved " +
              name +
              " · $" +
              price +
              " / " +
              interval.toLowerCase() +
              " · " +
              cover,
          }
        },
      }}
      details={{
        title: "Plan details",
        children: (
          <FormField name="name" label="Plan name">
            <Input
              type="text"
              value={name}
              onChange={(e) => setName(e.target.value)}
            />
          </FormField>
        ),
      }}
      media={{
        title: "Plan artwork",
        children: (
          <Stack>
            <Choice
              label="Cover illustration"
              options={["Field atlas", "Studio grid"]}
              value={cover}
              onChange={setCover}
            />
            <div
              role="img"
              aria-label={cover}
              className={
                cover === "Field atlas"
                  ? "h-20 rounded-md bg-linear-to-br from-chart-1 to-muted"
                  : "h-20 rounded-md bg-linear-to-r from-chart-3 to-muted"
              }
            />
          </Stack>
        ),
      }}
      price={{
        title: "Pricing",
        children: (
          <FormField name="price" label="Price (USD)">
            <Input
              type="number"
              value={price}
              onChange={(e) => setPrice(e.target.value)}
            />
          </FormField>
        ),
      }}
      billing={{
        title: "Billing interval",
        children: (
          <Choice
            label="Bill every"
            options={["Month", "Year"]}
            value={interval}
            onChange={setInterval}
          />
        ),
      }}
    />
  )
}
