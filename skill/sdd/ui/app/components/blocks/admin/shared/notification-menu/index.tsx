"use client"

import { Button } from "@/components/ui/button"
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuGroup,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu"
import { Bell } from "lucide-react"

export function Notifications({
  items,
  onDismiss,
  onOpen,
}: {
  items: { id: string; label: string }[]
  onDismiss: (id: string) => void
  onOpen: (id: string) => void
}) {
  return (
    <span data-block="shared/notification-menu">
      <DropdownMenu>
        <DropdownMenuTrigger
          render={
            <Button
              size="sm"
              variant="outline"
              aria-label={"Notifications, " + items.length + " unread"}
            />
          }
        >
          <Bell />
          {items.length}
        </DropdownMenuTrigger>
        <DropdownMenuContent align="end" className="min-w-60">
          <DropdownMenuGroup>
            {items.length ? (
              items.map((item) => (
                <div key={item.id}>
                  <DropdownMenuItem onClick={() => onOpen(item.id)}>
                    {item.label}
                  </DropdownMenuItem>
                  <DropdownMenuItem onClick={() => onDismiss(item.id)}>
                    Dismiss {item.label}
                  </DropdownMenuItem>
                </div>
              ))
            ) : (
              <DropdownMenuItem disabled>No unread alerts</DropdownMenuItem>
            )}
          </DropdownMenuGroup>
        </DropdownMenuContent>
      </DropdownMenu>
    </span>
  )
}
