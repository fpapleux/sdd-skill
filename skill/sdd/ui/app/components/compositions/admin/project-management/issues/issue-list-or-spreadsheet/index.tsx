"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  issues,
}: {
  issues: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="project-management/issues/issue-list-or-spreadsheet">
      <RecordCollection {...issues} />
    </AdminComposition>
  )
}
