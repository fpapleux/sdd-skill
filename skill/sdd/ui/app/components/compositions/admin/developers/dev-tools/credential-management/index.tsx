"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { CredentialSummary } from "@/components/blocks/admin/shared/credential-summary"
export function Composition({
  environment,
  credential,
}: {
  environment: ComponentProps<typeof FormSection>
  credential: ComponentProps<typeof CredentialSummary>
}) {
  return (
    <AdminComposition id="developers/dev-tools/credential-management">
      <Stack>
        <FormSection {...environment} />
        <CredentialSummary {...credential} />
      </Stack>
    </AdminComposition>
  )
}
