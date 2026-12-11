"use client"
import Link from "next/link"
import { type ReactNode } from "react"
import {
  Card,
  CardHeader,
  CardTitle,
  CardDescription,
  CardContent,
  CardAction,
} from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Facts } from "@/components/blocks/admin/surfaces"

export function RecordCard({
  name,
  href,
  status,
  facts,
  action,
}: {
  name: string
  href: string
  status: string
  facts: [string, ReactNode][]
  action?: ReactNode
}) {
  return (
    <Card data-block="shared/record-card">
      <CardHeader>
        <CardDescription>
          <Badge variant="secondary">{status}</Badge>
        </CardDescription>
        <CardTitle>
          <Link href={href}>{name}</Link>
        </CardTitle>
        {action && <CardAction>{action}</CardAction>}
      </CardHeader>
      <CardContent>
        <Facts items={facts} />
      </CardContent>
    </Card>
  )
}
