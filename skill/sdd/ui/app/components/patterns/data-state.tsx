import * as React from "react"
import { CircleAlertIcon, InboxIcon } from "lucide-react"

import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert"
import {
  Empty,
  EmptyContent,
  EmptyDescription,
  EmptyHeader,
  EmptyMedia,
  EmptyTitle,
} from "@/components/ui/empty"
import { Skeleton } from "@/components/ui/skeleton"

export type DataStatus = "loading" | "empty" | "error" | "ready"

export type EmptyState = {
  title: string
  description?: string
  icon?: React.ReactNode
  action?: React.ReactNode
}

export type ErrorState = {
  title?: string
  description: string
  action?: React.ReactNode
}

/**
 * The one way to show a data view's states. Every list, table, chart or
 * card grid that loads data renders through it: a skeleton while loading,
 * an empty state when there is nothing, an error with a way out, or the
 * data itself (children) when ready.
 */
export function DataState({
  status,
  empty,
  error,
  loading,
  children,
}: {
  status: DataStatus
  empty: EmptyState
  error?: ErrorState
  loading?: React.ReactNode
  children?: React.ReactNode
}) {
  if (status === "loading") {
    return (
      <div
        data-slot="data-state"
        data-status="loading"
        role="status"
        aria-label="Loading"
        className="flex flex-col gap-(--gap-sm)"
      >
        {loading ?? (
          <>
            <Skeleton className="h-8 w-full" />
            <Skeleton className="h-8 w-full" />
            <Skeleton className="h-8 w-2/3" />
          </>
        )}
      </div>
    )
  }
  if (status === "error") {
    return (
      <Alert variant="destructive" data-slot="data-state" data-status="error">
        <CircleAlertIcon />
        <AlertTitle>{error?.title ?? "Something went wrong"}</AlertTitle>
        <AlertDescription>
          {error?.description ?? "The data could not be loaded."}
          {error?.action ? <div className="pt-2">{error.action}</div> : null}
        </AlertDescription>
      </Alert>
    )
  }
  if (status === "empty") {
    return (
      <Empty data-slot="data-state" data-status="empty" className="border-(length:--border-width)">
        <EmptyHeader>
          <EmptyMedia variant="icon">{empty.icon ?? <InboxIcon />}</EmptyMedia>
          <EmptyTitle>{empty.title}</EmptyTitle>
          {empty.description ? (
            <EmptyDescription>{empty.description}</EmptyDescription>
          ) : null}
        </EmptyHeader>
        {empty.action ? <EmptyContent>{empty.action}</EmptyContent> : null}
      </Empty>
    )
  }
  return <>{children}</>
}
