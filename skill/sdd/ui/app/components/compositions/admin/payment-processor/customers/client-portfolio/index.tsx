"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import {
  FactPanel,
  RecordCollection,
} from "@/components/compositions/admin/record-regions"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  client,
  work,
  payments,
}: {
  client: ComponentProps<typeof FactPanel>
  work: ComponentProps<typeof RecordCollection>
  payments: ComponentProps<typeof FormSection>
}) {
  return (
    <AdminComposition id="payment-processor/customers/client-portfolio">
      <Grid columns="main-aside">
        <Stack>
          <RecordCollection {...work} />
          <FormSection {...payments} />
        </Stack>
        <FactPanel {...client} />
      </Grid>
    </AdminComposition>
  )
}
