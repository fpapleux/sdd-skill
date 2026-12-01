import * as React from "react"

import { Page, Section, Stack } from "@/components/layout"

import { PageHeader, type Crumb } from "./page-header"

/**
 * A collection of records: a header with the main action, an optional
 * toolbar (search, filters), then the list itself, usually a DataTable.
 */
export function ListPage({
  title,
  description,
  breadcrumbs,
  actions,
  toolbar,
  children,
}: {
  title: string
  description?: string
  breadcrumbs?: Crumb[]
  actions?: React.ReactNode
  toolbar?: React.ReactNode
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
      <Section>
        {toolbar ? (
          <Stack direction="row" gap="sm" align="center">
            {toolbar}
          </Stack>
        ) : null}
        {children}
      </Section>
    </Page>
  )
}
