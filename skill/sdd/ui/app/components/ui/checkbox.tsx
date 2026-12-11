"use client"

import { Checkbox as CheckboxPrimitive } from "@base-ui/react/checkbox"
import { cn } from "@/lib/utils"
import { CheckIcon } from "lucide-react"

function Checkbox({ className, ...props }: CheckboxPrimitive.Root.Props) {
  return (
    <CheckboxPrimitive.Root
      data-slot="checkbox"
      className={cn(
        "peer relative flex size-4 shrink-0 items-center justify-center rounded-(--corner-compact) border-(length:--border-width) border-input transition-colors outline-none group-has-disabled/field:opacity-(--opacity-50) group-has-[:focus-visible]/field-label:ring-0 group-has-[:focus-visible]/field-label:not-data-checked:border-input after:absolute after:-inset-x-3 after:-inset-y-2 focus-visible:border-ring focus-visible:ring-(length:--focus-width) focus-visible:ring-ring/(--opacity-50) disabled:cursor-not-allowed disabled:opacity-(--opacity-50) aria-invalid:border-destructive aria-invalid:ring-(length:--focus-width) aria-invalid:ring-destructive/(--opacity-20) aria-invalid:aria-checked:border-primary dark:bg-input/(--opacity-30) dark:aria-invalid:border-destructive/(--opacity-50) dark:aria-invalid:ring-destructive/(--opacity-40) data-checked:border-primary data-checked:bg-primary data-checked:text-primary-foreground group-has-[:focus-visible]/field-label:data-checked:border-primary dark:data-checked:bg-primary",
        className
      )}
      {...props}
    >
      <CheckboxPrimitive.Indicator
        data-slot="checkbox-indicator"
        className="grid place-content-center text-current transition-none [&>svg]:size-3.5"
      >
        <CheckIcon />
      </CheckboxPrimitive.Indicator>
    </CheckboxPrimitive.Root>
  )
}

export { Checkbox }
