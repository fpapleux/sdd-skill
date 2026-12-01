import * as React from "react"

import { Page } from "@/components/layout"

import { PageHeader, type Crumb } from "./page-header"

/**
 * Create or edit one thing: a narrow page holding a single Form.
 */
export function FormPage({
  title,
  description,
  breadcrumbs,
  children,
}: {
  title: string
  description?: string
  breadcrumbs?: Crumb[]
  children: React.ReactNode
}) {
  return (
    <Page width="narrow">
      <PageHeader
        title={title}
        description={description}
        breadcrumbs={breadcrumbs}
      />
      {children}
    </Page>
  )
}
