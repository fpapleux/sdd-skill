"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import {
  EditableChecklist,
  FactPanel,
} from "@/components/compositions/admin/record-regions"
import { Notes } from "@/components/blocks/admin/shared/notes-and-comments"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  description,
  subtasks,
  comments,
  summary,
}: {
  description: ComponentProps<typeof FactPanel>
  subtasks: ComponentProps<typeof EditableChecklist>
  comments: ComponentProps<typeof Notes>
  summary: ComponentProps<typeof FactPanel>
}) {
  return (
    <AdminComposition id="project-management/issues/description-and-subtasks">
      <Grid columns="main-aside">
        <Stack>
          <FactPanel {...description} />
          <EditableChecklist {...subtasks} />
          <Notes {...comments} />
        </Stack>
        <FactPanel {...summary} />
      </Grid>
    </AdminComposition>
  )
}
