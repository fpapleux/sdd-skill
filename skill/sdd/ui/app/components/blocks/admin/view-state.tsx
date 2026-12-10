"use client"
import {
  createContext,
  useContext,
  type ComponentProps,
  type ReactNode,
} from "react"
import type { DataState } from "@/components/patterns"
type ViewState = Omit<ComponentProps<typeof DataState>, "children">
const StateContext = createContext<ViewState>({
  status: "ready",
  empty: { title: "No records" },
})

/** Bind a feature's query state and retry action around its chosen composition. */
export function AdminViewState({
  children,
  ...state
}: ViewState & { children: ReactNode }) {
  return <StateContext.Provider value={state}>{children}</StateContext.Provider>
}

export function useAdminViewState() {
  return useContext(StateContext)
}
