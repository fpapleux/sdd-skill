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
    <AdminComposition id="original/users-and-tasks/user-directory-table">
      <RecordCollection {...directory} />
    </AdminComposition>
  )
}
