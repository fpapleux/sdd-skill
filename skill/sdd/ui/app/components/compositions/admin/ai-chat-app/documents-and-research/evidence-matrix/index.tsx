"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { EvidenceComparison } from "@/components/blocks/admin/shared/evidence-comparison"
export function Composition({
  matrix,
}: {
  matrix: ComponentProps<typeof EvidenceComparison>
}) {
  return (
    <AdminComposition id="ai-chat-app/documents-and-research/evidence-matrix">
      <EvidenceComparison {...matrix} />
    </AdminComposition>
  )
}
