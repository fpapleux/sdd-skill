import * as React from "react"

import { Grid, Heading, Page, Stack, Text } from "@/components/layout"
import { Card, CardContent } from "@/components/ui/card"

import { PageHeader } from "./page-header"

export type SettingsGroup = {
  id: string
  title: string
  description?: string
  content: React.ReactNode
}

/**
 * Preferences in groups: each group's title and help on the left, its
 * controls in a card on the right.
 */
export function SettingsPage({
  title,
  description,
  groups,
}: {
  title: string
  description?: string
  groups: SettingsGroup[]
}) {
  return (
    <Page width="default">
      <PageHeader title={title} description={description} />
      <Stack gap="lg">
        {groups.map((group) => (
          <Grid key={group.id} columns="aside-main" gap="lg">
            <Stack gap="sm">
              <Heading level="subheading" as="h2">
                {group.title}
              </Heading>
              {group.description ? (
                <Text tone="muted">{group.description}</Text>
              ) : null}
            </Stack>
            <Card>
              <CardContent>{group.content}</CardContent>
            </Card>
          </Grid>
        ))}
      </Stack>
    </Page>
  )
}
