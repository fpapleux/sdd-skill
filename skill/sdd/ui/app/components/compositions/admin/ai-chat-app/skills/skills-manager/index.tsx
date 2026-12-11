"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  installed,
  recent,
}: {
  installed: ComponentProps<typeof Panel>
  recent: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="ai-chat-app/skills/skills-manager">
      <Grid columns="two">
        <Panel {...installed} />
        <Panel {...recent} />
      </Grid>
    </AdminComposition>
  )
}
