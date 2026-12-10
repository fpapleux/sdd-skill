"use client"

import { useAdminViewState } from "@/components/blocks/admin/view-state"
import { Button } from "@/components/ui/button"
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuGroup,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu"
import { Ellipsis } from "lucide-react"

export function RowActions({
  label,
  actions,
}: {
  label: string
  actions: { name: string; run: () => void }[]
}) {
  const ready = useAdminViewState().status === "ready"
  return (
    <span data-block="shared/record-row-actions">
      {/* The popup renders in a portal outside the inert row. Reset it if the data expires. */}
      <DropdownMenu key={ready ? "ready" : "unavailable"}>
        <DropdownMenuTrigger
          disabled={!ready}
          render={
            <Button size="icon-sm" variant="outline" aria-label={label} />
          }
        >
          <Ellipsis />
        </DropdownMenuTrigger>
        <DropdownMenuContent align="end">
          <DropdownMenuGroup>
            {actions.map((a) => (
              <DropdownMenuItem key={a.name} onClick={a.run}>
                {a.name}
              </DropdownMenuItem>
            ))}
          </DropdownMenuGroup>
        </DropdownMenuContent>
      </DropdownMenu>
    </span>
  )
}
