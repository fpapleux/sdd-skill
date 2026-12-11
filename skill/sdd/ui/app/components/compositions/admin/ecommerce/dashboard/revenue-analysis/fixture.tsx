"use client"
import { Composition } from "./index"
import {
  metrics,
  periods,
} from "@/components/compositions/admin/ecommerce/commerce-data"

export default function Fixture() {
  return (
    <Composition
      metrics={{ metrics: metrics }}
      comparison={{
        title: "Revenue comparison",
        unit: "USD",
        periods: periods,
      }}
      channels={{
        title: "Sales channels",
        items: [
          { label: "Online store", count: 128 },
          { label: "Retail", count: 58 },
        ],
      }}
      trend={{
        label: "Conversion rate",
        value: "3.8%",
        comparison: "+0.4 points this month",
        series: [22, 24, 23, 29, 30, 27, 38],
      }}
      categories={{
        title: "Revenue mix",
        items: [
          { label: "Desk goods", count: 64 },
          { label: "Lighting", count: 36 },
        ],
      }}
    />
  )
}
