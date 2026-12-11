"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { SettingsNavigation } from "@/components/blocks/admin/settings/settings-navigation"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
export function Composition({
  navigation,
  fields,
}: {
  navigation: ComponentProps<typeof SettingsNavigation>
  fields: ComponentProps<typeof FormSection>
}) {
  return (
    <AdminComposition id="original/settings/settings-form">
      <Grid columns="aside-main">
        <SettingsNavigation {...navigation} />
        <FormSection {...fields} />
      </Grid>
    </AdminComposition>
  )
}
