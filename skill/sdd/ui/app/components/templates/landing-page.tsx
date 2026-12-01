import * as React from "react"

import { Grid, Page, Section, Stack } from "@/components/layout"
import {
  Card,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"

import { PageHeader } from "./page-header"

export type Feature = {
  title: string
  description: string
}

/**
 * A public front page or a first-run screen: a headline with calls to
 * action, a grid of features, then any further sections.
 */
export function LandingPage({
  title,
  description,
  actions,
  features,
  children,
}: {
  title: string
  description?: string
  actions?: React.ReactNode
  features?: Feature[]
  children?: React.ReactNode
}) {
  return (
    <Page width="default">
      <Stack gap="lg">
        <PageHeader level="display" title={title} description={description} />
        {actions ? (
          <Stack direction="row" gap="sm">
            {actions}
          </Stack>
        ) : null}
      </Stack>
      {features?.length ? (
        <Section>
          <Grid columns="three">
            {features.map((feature) => (
              <Card key={feature.title}>
                <CardHeader>
                  <CardTitle>{feature.title}</CardTitle>
                  <CardDescription>{feature.description}</CardDescription>
                </CardHeader>
              </Card>
            ))}
          </Grid>
        </Section>
      ) : null}
      {children}
    </Page>
  )
}
