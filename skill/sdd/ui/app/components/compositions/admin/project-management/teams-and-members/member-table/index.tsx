"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  directory,
}: {
  directory: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="project-management/teams-and-members/member-table">
      <RecordCollection {...directory} />
    </AdminComposition>
  )
}
