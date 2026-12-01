import * as React from "react"

import { Stack } from "@/components/layout"
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"

/** One gallery entry: the component's name, what it is for, and a sample. */
export function Demo({
  name,
  use,
  children,
}: {
  name: string
  use: string
  children: React.ReactNode
}) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>{name}</CardTitle>
        <CardDescription>{use}</CardDescription>
      </CardHeader>
      <CardContent>
        <Stack gap="md">{children}</Stack>
      </CardContent>
    </Card>
  )
}
