"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      projects={{
        title: "Project portfolio",
        identityLabel: "Project",
        records: [
          {
            id: "1",
            name: "Field atlas",
            status: "On track",
            facts: [
              ["Owner", "Nora Vale"],
              ["Target", "18 Dec"],
              ["Progress", "72%"],
            ],
            description: "A reference atlas for the field research team.",
          },
          {
            id: "2",
            name: "Intake tools",
            status: "At risk",
            facts: [
              ["Owner", "Ivo Chen"],
              ["Target", "22 Dec"],
              ["Progress", "48%"],
            ],
            description: "A lightweight intake process for studio requests.",
          },
          {
            id: "3",
            name: "Pilot operations",
            status: "On track",
            facts: [
              ["Owner", "Ana Reed"],
              ["Target", "8 Jan"],
              ["Progress", "30%"],
            ],
            description: "Prepare two pilot teams for onboarding.",
          },
        ],
        mode: "table",
        filterDate: false,
      }}
    />
  )
}
