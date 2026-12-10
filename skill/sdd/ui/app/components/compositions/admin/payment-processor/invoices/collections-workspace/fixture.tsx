"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Stack } from "@/components/layout"
import { currency } from "@/components/compositions/admin/payment-processor/invoice-document"
export default function Fixture() {
  const [balance, setBalance] = useState(95),
    [credit, setCredit] = useState(""),
    [events, setEvents] = useState([
      {
        id: "0",
        title: "Payment overdue",
        context: "Core subscription · $95.00 outstanding",
        iso: "2026-12-10T08:00:00Z",
        time: "08:00 UTC",
      },
    ])
  return (
    <Composition
      balance={{
        title: "INV-2043 · Rowan Press",
        facts: [
          ["Invoice amount", "$95.00"],
          ["Outstanding", currency(balance)],
          ["Status", balance === 0 ? "Settled" : "Overdue"],
        ],
      }}
      adjustment={{
        title: "Adjust balance",
        children: (
          <Stack>
            <label>
              Credit amount (USD)
              <Input
                type="number"
                value={credit}
                onChange={(e) => setCredit(e.target.value)}
              />
            </label>
            <Button
              disabled={!(Number(credit) > 0 && Number(credit) <= balance)}
              onClick={() => {
                const amount = Number(credit)
                setBalance(balance - amount)
                setEvents([
                  ...events,
                  {
                    id: crypto.randomUUID(),
                    title: "Account credit",
                    context: currency(amount),
                    iso: new Date().toISOString(),
                    time: "Just now",
                  },
                ])
                setCredit("")
              }}
            >
              Apply credit
            </Button>
          </Stack>
        ),
      }}
      activity={{ events }}
    />
  )
}
