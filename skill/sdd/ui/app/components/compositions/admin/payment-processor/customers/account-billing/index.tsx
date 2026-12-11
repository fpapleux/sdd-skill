"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import {
  FactPanel,
  RecordCollection,
} from "@/components/compositions/admin/record-regions"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  account,
  methods,
  invoices,
}: {
  account: ComponentProps<typeof FactPanel>
  methods: ComponentProps<typeof FactPanel>
  invoices: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="payment-processor/customers/account-billing">
      <Stack>
        <Grid columns="two">
          <FactPanel {...account} />
          <FactPanel {...methods} />
        </Grid>
        <RecordCollection {...invoices} />
      </Stack>
    </AdminComposition>
  )
}
