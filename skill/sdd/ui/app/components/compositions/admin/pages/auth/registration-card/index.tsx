"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { AccountAccessCard } from "@/components/blocks/admin/shared/account-access-card"
export function Composition({
  access,
}: {
  access: ComponentProps<typeof AccountAccessCard>
}) {
  return (
    <AdminComposition id="pages/auth/registration-card">
      <AccountAccessCard {...access} />
    </AdminComposition>
  )
}
