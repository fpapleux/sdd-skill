"use client"
import { createContext, useContext, useState, type ReactNode } from "react"
import Link from "next/link"
import { AdminViewState } from "@/components/compositions/admin/composition"
import { type DataStatus } from "@/components/patterns"
import { Button } from "@/components/ui/button"
export const root = "/gallery/admin/ecommerce"
export type ProductRouteProps = {
  searchParams: Promise<{ product?: string | string[] }>
}
const PreviewContext = createContext<{
  productId?: string
  state: DataStatus
  reset: () => void
  message: (text: string) => void
}>({
  state: "ready" as DataStatus,
  reset: () => {},
  message: () => {},
})
export const usePreview = () => useContext(PreviewContext)
export function Preview({
  children,
  productId,
}: {
  children: ReactNode
  productId?: string | string[]
}) {
  const [state, setState] = useState<DataStatus>("ready")
  const [notice, setNotice] = useState("")
  return (
    <PreviewContext.Provider
      value={{
        productId: Array.isArray(productId) ? productId[0] : productId,
        state,
        reset: () => setState("ready"),
        message: setNotice,
      }}
    >
      <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-2 border-b-(length:--border-width) px-4 py-2">
        <label className="inline-flex items-center gap-2 text-sm text-muted-foreground">
          Preview state
          <select
            value={state}
            className="rounded border-(length:--border-width) bg-background p-1 text-foreground"
            onChange={(e) => setState(e.target.value as DataStatus)}
          >
            {["ready", "loading", "empty", "error"].map((s) => (
              <option key={s}>{s}</option>
            ))}
          </select>
        </label>
        <span role="status">{notice}</span>
      </div>
      {children}
    </PreviewContext.Provider>
  )
}
export function FixtureState({ children }: { children: ReactNode }) {
  const { state, reset } = usePreview()
  return (
    <AdminViewState
      status={state}
      empty={{
        title: "No products",
        description: "The catalog has no products to display.",
      }}
      error={{
        description: "The product catalog could not be loaded.",
        action: <Button onClick={reset}>Try again</Button>,
      }}
    >
      {children}
    </AdminViewState>
  )
}
type FixtureActionProps =
  { mode: "list" } | { mode: "edit" } | { mode: "detail"; productId: string }
export function FixtureActions(props: FixtureActionProps) {
  const { mode } = props
  const unavailable = usePreview().state !== "ready"
  if (mode === "edit")
    return (
      <>
        <Button
          variant="outline"
          type="submit"
          form="gallery-product-editor"
          value="draft"
          formNoValidate
          disabled={unavailable}
        >
          Save draft
        </Button>
        <Button
          type="submit"
          form="gallery-product-editor"
          disabled={unavailable}
        >
          Save product
        </Button>
      </>
    )
  if (unavailable)
    return (
      <Button disabled>
        {mode === "list" ? "Add product" : "Edit product"}
      </Button>
    )
  return (
    <Button
      render={
        <Link
          href={
            root +
            (mode === "list"
              ? "/product-edit/product-setup-wizard"
              : "/product-edit/grouped-product-editor?product=" +
                encodeURIComponent(props.productId))
          }
        />
      }
      nativeButton={false}
    >
      {mode === "list" ? "Add product" : "Edit product"}
    </Button>
  )
}
