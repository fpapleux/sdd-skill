"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { DependencyMap } from "@/components/blocks/admin/shared/dependency-map"
import { HealthPanel } from "@/components/blocks/admin/shared/activity-and-health-panel"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  canvas,
  health,
  path,
  attention,
}: {
  canvas: ComponentProps<typeof DependencyMap>
  health: ComponentProps<typeof HealthPanel>
  path: ComponentProps<typeof FactPanel>
  attention: ComponentProps<typeof HealthPanel>
}) {
  return (
    <AdminComposition id="project-management/dashboard/dependency-overview">
      <Grid columns="main-aside">
        <DependencyMap {...canvas} />
        <Stack>
          <HealthPanel {...health} />
          <FactPanel {...path} />
          <HealthPanel {...attention} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
