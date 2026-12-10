"use client"
import { PageHeader } from "@/components/templates/page-header"
import { type ComponentProps } from "react"

export function RecordHeader(props: ComponentProps<typeof PageHeader>) {
  return (
    <div data-block="shared/record-detail-header">
      <PageHeader {...props} />
    </div>
  )
}
