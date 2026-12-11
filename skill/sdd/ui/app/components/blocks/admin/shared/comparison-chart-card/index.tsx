"use client"

import { useState } from "react"
import {
  ChartContainer,
  ChartTooltip,
  ChartTooltipContent,
} from "@/components/ui/chart"
import { BarChart, Bar, XAxis, CartesianGrid } from "recharts"
import { Panel, Choice } from "@/components/blocks/admin/surfaces"

export function ComparisonChart({
  title,
  unit,
  periods,
}: {
  title: string
  unit: string
  periods: {
    name: string
    points: { label: string; current: number; previous: number }[]
  }[]
}) {
  const [selected, setSelected] = useState(periods[0]?.name ?? "")
  const points =
    (periods.find((p) => p.name === selected) ?? periods[0])?.points ?? []
  return (
    <Panel
      id="shared/comparison-chart-card"
      title={title}
      description={unit}
      action={
        <Choice
          label="Period"
          value={selected}
          onChange={setSelected}
          options={periods.map((p) => p.name)}
        />
      }
    >
      <strong className="text-2xl">
        {points.reduce((s, p) => s + p.current, 0).toLocaleString("en-US")}{" "}
        {unit}
      </strong>
      <ChartContainer
        className="h-48 w-full"
        config={{
          current: { label: "Current", color: "var(--chart-1)" },
          previous: { label: "Prior", color: "var(--chart-3)" },
        }}
      >
        <BarChart accessibilityLayer data={points}>
          <CartesianGrid vertical={false} />
          <XAxis dataKey="label" />
          <ChartTooltip content={<ChartTooltipContent />} />
          <Bar dataKey="current" fill="var(--color-current)" radius={3} />
          <Bar dataKey="previous" fill="var(--color-previous)" radius={3} />
        </BarChart>
      </ChartContainer>
      <div className="flex gap-4 text-xs">
        <span className="border-l-(length:--border-heavy) border-chart-1 pl-2">Current period</span>
        <span className="border-l-(length:--border-heavy) border-chart-3 pl-2">Prior period</span>
      </div>
    </Panel>
  )
}
