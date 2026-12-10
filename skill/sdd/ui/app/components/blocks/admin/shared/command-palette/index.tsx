"use client"

import { useState, useEffect, useRef } from "react"
import { Button } from "@/components/ui/button"
import {
  Command,
  CommandInput,
  CommandList,
  CommandGroup,
  CommandItem,
  CommandEmpty,
} from "@/components/ui/command"
import {
  Dialog,
  DialogTitle,
  DialogDescription,
  DialogContent,
} from "@/components/ui/dialog"
import { Search } from "lucide-react"

export function CommandPalette({
  groups,
}: {
  groups: { label: string; commands: { label: string; run: () => void }[] }[]
}) {
  const [open, setOpen] = useState(false)
  const trigger = useRef<HTMLButtonElement>(null)
  useEffect(() => {
    const handle = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault()
        setOpen((v) => !v)
      }
    }
    window.addEventListener("keydown", handle)
    return () => window.removeEventListener("keydown", handle)
  }, [])
  return (
    <div data-block="shared/command-palette">
      <Button
        ref={trigger}
        variant="outline"
        size="sm"
        onClick={() => setOpen(true)}
      >
        <Search />
        Search
      </Button>
      <Dialog
        open={open}
        onOpenChange={(v) => {
          setOpen(v)
          if (!v) trigger.current?.focus()
        }}
      >
        <DialogContent>
          <DialogTitle>Search admin destinations</DialogTitle>
          <DialogDescription className="sr-only">
            Choose a destination to open its preview.
          </DialogDescription>
          <Command>
            <CommandInput placeholder="Find a destination" />
            <CommandList>
              <CommandEmpty>No matches</CommandEmpty>
              {groups.map((g) => (
                <CommandGroup key={g.label} heading={g.label}>
                  {g.commands.map((c) => (
                    <CommandItem
                      key={c.label}
                      onSelect={() => {
                        setOpen(false)
                        c.run()
                      }}
                    >
                      {c.label}
                    </CommandItem>
                  ))}
                </CommandGroup>
              ))}
            </CommandList>
          </Command>
        </DialogContent>
      </Dialog>
    </div>
  )
}
