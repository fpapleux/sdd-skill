import * as React from "react"

import { Grid, Page, Stack } from "@/components/layout"
import { Badge } from "@/components/ui/badge"
import {
  Card,
  CardAction,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"

import { PageHeader } from "./page-header"

export type Stat = {
  label: string
  value: string
  change?: string
}

/**
 * An overview: a row of key figures, then sections of charts, tables and
 * lists. Wide, for data-dense screens.
 */
export function DashboardPage({
  title,
  description,
  actions,
  stats,
  children,
}: {
  title: string
  description?: string
  actions?: React.ReactNode
  stats?: Stat[]
  children: React.ReactNode
}) {
  return (
    <Page width="wide">
      <PageHeader title={title} description={description} actions={actions} />
      {stats?.length ? (
        <Grid columns="four">
          {stats.map((stat) => (
            <Card key={stat.label}>
              <CardHeader>
                <CardDescription>{stat.label}</CardDescription>
                <CardTitle>{stat.value}</CardTitle>
                {stat.change ? (
                  <CardAction>
                    <Badge variant="secondary">{stat.change}</Badge>
                  </CardAction>
                ) : null}
              </CardHeader>
            </Card>
          ))}
        </Grid>
      ) : null}
      <Stack gap="lg">{children}</Stack>
    </Page>
  )
}
