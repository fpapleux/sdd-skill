"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  projects,
}: {
  projects: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="project-management/projects/portfolio-comparison">
      <RecordCollection {...projects} />
    </AdminComposition>
  )
}
