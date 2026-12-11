"use client"

import { ChartContainer } from "@/components/ui/chart"
import { LineChart, Line } from "recharts"
import { Panel } from "@/components/blocks/admin/surfaces"

export function MetricCard({
  label,
  value,
  comparison,
  series,
}: {
  label: string
  value: string
  comparison: string
  series: number[]
}) {
  return (
    <Panel id="shared/metric-card" title={label} description={comparison}>
      <strong className="text-2xl">{value}</strong>
      <ChartContainer
        className="h-16 w-full"
        config={{ value: { label, color: "var(--chart-1)" } }}
      >
        <LineChart accessibilityLayer data={series.map((value) => ({ value }))}>
          <Line
            isAnimationActive={false}
            dataKey="value"
            stroke="var(--color-value)"
            dot={false}
            strokeWidth="var(--chart-line-width)"
          />
        </LineChart>
      </ChartContainer>
    </Panel>
  )
}
