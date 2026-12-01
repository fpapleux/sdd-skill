import * as React from "react"

import { Page, Stack, Text } from "@/components/layout"
import {
  Card,
  CardContent,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"

/**
 * Sign in, sign up, reset a password: one card on a narrow page, holding a
 * Form and an optional footer (a link to the other flow).
 */
export function AuthPage({
  title,
  description,
  footer,
  children,
}: {
  title: string
  description?: string
  footer?: React.ReactNode
  children: React.ReactNode
}) {
  return (
    <Page width="narrow">
      <Stack gap="lg" justify="center">
        <Card>
          <CardHeader>
            <CardTitle>{title}</CardTitle>
            {description ? <Text tone="muted">{description}</Text> : null}
          </CardHeader>
          <CardContent>{children}</CardContent>
          {footer ? <CardFooter>{footer}</CardFooter> : null}
        </Card>
      </Stack>
    </Page>
  )
}
