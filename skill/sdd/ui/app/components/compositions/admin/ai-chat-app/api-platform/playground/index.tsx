"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { Composer } from "@/components/blocks/admin/shared/composer"
import { ArtifactPane } from "@/components/blocks/admin/shared/artifact-pane"
export function Composition({
  input,
  output,
}: {
  input: ComponentProps<typeof Composer>
  output: ComponentProps<typeof ArtifactPane>
}) {
  return (
    <AdminComposition id="ai-chat-app/api-platform/playground">
      <Grid columns="two">
        <Composer {...input} />
        <ArtifactPane {...output} />
      </Grid>
    </AdminComposition>
  )
}
