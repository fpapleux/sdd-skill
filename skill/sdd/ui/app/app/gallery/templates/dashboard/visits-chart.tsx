"use client"

import { Area, AreaChart, CartesianGrid, XAxis } from "recharts"

import {
  ChartContainer,
  ChartTooltip,
  ChartTooltipContent,
  type ChartConfig,
} from "@/components/ui/chart"

const data = [
  { month: "Jan", visits: 186 },
  { month: "Feb", visits: 305 },
  { month: "Mar", visits: 237 },
  { month: "Apr", visits: 273 },
  { month: "May", visits: 209 },
  { month: "Jun", visits: 314 },
]

const config = {
  visits: { label: "Visits", color: "var(--chart-2)" },
} satisfies ChartConfig

export function VisitsChart() {
  return (
    <ChartContainer config={config}>
      <AreaChart accessibilityLayer data={data}>
        <CartesianGrid vertical={false} />
        <XAxis dataKey="month" tickLine={false} axisLine={false} />
        <ChartTooltip content={<ChartTooltipContent />} />
        <Area
          dataKey="visits"
          type="natural"
          fill="var(--color-visits)"
          fillOpacity="var(--opacity-30)"
          stroke="var(--color-visits)"
        />
      </AreaChart>
    </ChartContainer>
  )
}
