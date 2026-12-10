"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { SettingsNavigation } from "@/components/blocks/admin/settings/settings-navigation"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
export function Composition({
  navigation,
  payment,
  plan,
}: {
  navigation: ComponentProps<typeof SettingsNavigation>
  payment: ComponentProps<typeof FactPanel>
  plan: ComponentProps<typeof FormSection>
}) {
  return (
    <AdminComposition id="original/settings/billing-and-plan-management">
      <Grid columns="aside-main">
        <SettingsNavigation {...navigation} />
        <Stack>
          <FactPanel {...payment} />
          <FormSection {...plan} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
