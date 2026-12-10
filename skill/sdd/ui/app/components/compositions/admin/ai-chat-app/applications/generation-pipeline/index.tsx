"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { Composer } from "@/components/blocks/admin/shared/composer"
import { RunStatus } from "@/components/blocks/admin/shared/run-and-approval-status"
import { AssetLibrary } from "@/components/blocks/admin/shared/asset-library-and-preview"
export function Composition({
  prompt,
  stages,
  outputs,
}: {
  prompt: ComponentProps<typeof Composer>
  stages: ComponentProps<typeof RunStatus>
  outputs: ComponentProps<typeof AssetLibrary>
}) {
  return (
    <AdminComposition id="ai-chat-app/applications/generation-pipeline">
      <Stack>
        <Grid columns="two">
          <Composer {...prompt} />
          <RunStatus {...stages} />
        </Grid>
        <AssetLibrary {...outputs} />
      </Stack>
    </AdminComposition>
  )
}
