"use client"

import {
  Card,
  CardHeader,
  CardTitle,
  CardDescription,
  CardContent,
} from "@/components/ui/card"
import { Grid } from "@/components/layout"

export function KpiStrip({
  metrics,
}: {
  metrics: { label: string; value: string; comparison: string }[]
}) {
  return (
    <div data-block="shared/kpi-strip">
      <Grid columns="three">
        {metrics.map((m) => (
          <Card key={m.label}>
            <CardHeader>
              <CardDescription>{m.label}</CardDescription>
              <CardTitle className="text-2xl tabular-nums">{m.value}</CardTitle>
            </CardHeader>
            <CardContent className="text-xs text-muted-foreground">
              {m.comparison}
            </CardContent>
          </Card>
        ))}
      </Grid>
    </div>
  )
}
