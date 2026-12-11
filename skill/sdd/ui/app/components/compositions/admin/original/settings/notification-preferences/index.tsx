"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { SettingsNavigation } from "@/components/blocks/admin/settings/settings-navigation"
import { PreferenceGroup } from "@/components/blocks/admin/settings/preference-group"
export function Composition({
  navigation,
  channels,
}: {
  navigation: ComponentProps<typeof SettingsNavigation>
  channels: ComponentProps<typeof PreferenceGroup>
}) {
  return (
    <AdminComposition id="original/settings/notification-preferences">
      <Grid columns="aside-main">
        <SettingsNavigation {...navigation} />
        <PreferenceGroup {...channels} />
      </Grid>
    </AdminComposition>
  )
}
