"use client"

import type { ReactNode } from "react"
import { DataState } from "@/components/patterns"
import { Skeleton } from "@/components/ui/skeleton"
import { useAdminViewState } from "@/components/blocks/admin/view-state"
import styles from "./composition.module.css"
export { AdminViewState } from "@/components/blocks/admin/view-state"

/** A named slot in a composition that renders its own permanent structure. */
export function AdminDataSlot({
  children,
  placeholder,
}: {
  children: ReactNode
  placeholder?: ReactNode
}) {
  return useAdminViewState().status === "ready"
    ? children
    : (placeholder ?? <Skeleton className="h-6 w-full" />)
}

/** Put the query state and its recovery action inside a retained panel. */
export function AdminStateFeedback() {
  const state = useAdminViewState()
  return state.status === "ready" ? null : <DataState {...state} />
}

export function AdminComposition({
  id,
  children,
  stateSlots = false,
}: {
  id: string
  children: ReactNode
  /** The composition supplies AdminDataSlot boundaries around its live data. */
  stateSlots?: boolean
}) {
  const state = useAdminViewState()
  const unavailable = state.status !== "ready"
  return (
    <section data-composition={id} className="grid min-w-0 gap-(--gap-lg)">
      {!stateSlots && unavailable && (
        <div className="z-10 m-2 w-auto max-w-md self-start justify-self-stretch rounded-lg bg-background p-2 [grid-area:1/1]">
          <DataState {...state} />
        </div>
      )}
      {stateSlots ? (
        children
      ) : (
        <div
          className={
            "grid min-w-0 content-start gap-(--gap-lg) [grid-area:1/1] " +
            (unavailable ? styles.unavailable : "")
          }
          inert={unavailable}
          aria-hidden={unavailable || undefined}
        >
          {children}
        </div>
      )}
    </section>
  )
}
