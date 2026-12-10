"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { SettingsNavigation } from "@/components/blocks/admin/settings/settings-navigation"
import { IntegrationCard } from "@/components/blocks/admin/settings/integration-card"
export function Composition({
  navigation,
  calendar,
  storage,
}: {
  navigation: ComponentProps<typeof SettingsNavigation>
  calendar: ComponentProps<typeof IntegrationCard>
  storage: ComponentProps<typeof IntegrationCard>
}) {
  return (
    <AdminComposition id="original/settings/connected-apps">
      <Grid columns="aside-main">
        <SettingsNavigation {...navigation} />
        <Stack>
          <IntegrationCard {...calendar} />
          <IntegrationCard {...storage} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
