import * as React from "react"
import NextLink from "next/link"

import { Heading, Stack, Text } from "@/components/layout"
import {
  Breadcrumb,
  BreadcrumbItem,
  BreadcrumbLink,
  BreadcrumbList,
  BreadcrumbPage,
  BreadcrumbSeparator,
} from "@/components/ui/breadcrumb"

export type Crumb = { title: string; href?: string }

/** The header every template starts with: trail, title, description, actions. */
export function PageHeader({
  title,
  badge,
  description,
  breadcrumbs,
  actions,
  level = "title",
}: {
  title: string
  badge?: React.ReactNode
  description?: string
  breadcrumbs?: Crumb[]
  actions?: React.ReactNode
  level?: "display" | "title"
}) {
  return (
    <Stack gap="sm">
      {breadcrumbs?.length ? (
        <Breadcrumb>
          <BreadcrumbList>
            {breadcrumbs.map((crumb, index) => (
              <React.Fragment key={crumb.title}>
                {index > 0 ? <BreadcrumbSeparator /> : null}
                <BreadcrumbItem>
                  {crumb.href ? (
                    <BreadcrumbLink render={<NextLink href={crumb.href} />}>
                      {crumb.title}
                    </BreadcrumbLink>
                  ) : (
                    <BreadcrumbPage>{crumb.title}</BreadcrumbPage>
                  )}
                </BreadcrumbItem>
              </React.Fragment>
            ))}
          </BreadcrumbList>
        </Breadcrumb>
      ) : null}
      <Stack direction="row" gap="md" align="end" justify="between">
        <Stack gap="sm">
          {badge ? (
            <Stack direction="row" gap="sm" align="center">
              <Heading level={level}>{title}</Heading>
              {badge}
            </Stack>
          ) : (
            <Heading level={level}>{title}</Heading>
          )}
          {description ? (
            <Text tone="muted" size="lg">
              {description}
            </Text>
          ) : null}
        </Stack>
        {actions ? (
          <Stack direction="row" gap="sm" align="center">
            {actions}
          </Stack>
        ) : null}
      </Stack>
    </Stack>
  )
}
