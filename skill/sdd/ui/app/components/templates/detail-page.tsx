import * as React from "react"

import { Grid, Page, Stack } from "@/components/layout"

import { PageHeader, type Crumb } from "./page-header"

/**
 * One record: a header with its actions, the main content in sections and
 * an optional side column for metadata.
 */
export function DetailPage({
  title,
  description,
  breadcrumbs,
  actions,
  aside,
  children,
}: {
  title: string
  description?: string
  breadcrumbs?: Crumb[]
  actions?: React.ReactNode
  aside?: React.ReactNode
  children: React.ReactNode
}) {
  return (
    <Page width="default">
      <PageHeader
        title={title}
        description={description}
        breadcrumbs={breadcrumbs}
        actions={actions}
      />
      {aside ? (
        <Grid columns="main-aside" gap="lg">
          <Stack gap="lg">{children}</Stack>
          <Stack gap="md">{aside}</Stack>
        </Grid>
      ) : (
        <Stack gap="lg">{children}</Stack>
      )}
    </Page>
  )
}
