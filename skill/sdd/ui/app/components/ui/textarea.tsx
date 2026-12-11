import * as React from "react"
import { cn } from "@/lib/utils"

function Textarea({ className, ...props }: React.ComponentProps<"textarea">) {
  return (
    <textarea
      data-slot="textarea"
      className={cn(
        "flex field-sizing-content min-h-16 w-full rounded-lg border-(length:--border-width) border-input bg-transparent px-2.5 py-2 text-base transition-colors outline-none placeholder:text-muted-foreground focus-visible:border-ring focus-visible:ring-(length:--focus-width) focus-visible:ring-ring/(--opacity-50) disabled:cursor-not-allowed disabled:bg-input/(--opacity-50) disabled:opacity-(--opacity-50) aria-invalid:border-destructive aria-invalid:ring-(length:--focus-width) aria-invalid:ring-destructive/(--opacity-20) md:text-sm dark:bg-input/(--opacity-30) dark:disabled:bg-input/(--opacity-80) dark:aria-invalid:border-destructive/(--opacity-50) dark:aria-invalid:ring-destructive/(--opacity-40)",
        className
      )}
      {...props}
    />
  )
}

export { Textarea }
