"use client"
import { Composition } from "./index"
import { useState } from "react"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
import type { CatalogRecord } from "@/components/compositions/admin/record-regions"
const members: CatalogRecord[] = [
  {
    id: "1",
    name: "Nora Vale",
    status: "Available",
    facts: [
      ["Team", "Field systems"],
      ["Role", "Research lead"],
      ["Assigned", "3 issues"],
    ],
    description: "Owns discovery and field research.",
  },
  {
    id: "2",
    name: "Ivo Chen",
    status: "At capacity",
    facts: [
      ["Team", "Studio tools"],
      ["Role", "Engineer"],
      ["Assigned", "6 issues"],
    ],
    description: "Maintains the studio intake tools.",
  },
  {
    id: "3",
    name: "Ana Reed",
    status: "Available",
    facts: [
      ["Team", "Field systems"],
      ["Role", "Producer"],
      ["Assigned", "4 issues"],
    ],
    description: "Coordinates pilot launches.",
  },
]
export default function Fixture() {
  const [selected, setSelected] = useState("0")
  const team = selected === "0" ? "Field systems" : "Studio tools"
  return (
    <Composition
      directory={{
        title: "Teams",
        items: [
          { id: "0", label: "Field systems", summary: "2 members" },
          { id: "1", label: "Studio tools", summary: "1 member" },
        ],
        selected,
        onSelect: setSelected,
        children: (
          <RecordCollection
            title={team + " roster"}
            identityLabel="Member"
            records={members.filter((m) => m.facts[0][1] === team)}
            mode="cards"
          />
        ),
      }}
    />
  )
}
