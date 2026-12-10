"use client"
import { useId } from "react"
import { Switch } from "@/components/ui/switch"
import { Label } from "@/components/ui/label"
export function LabelledSwitchField({
  label,
  checked,
  onChange,
  help,
}: {
  label: string
  checked: boolean
  onChange: (value: boolean) => void
  help?: string
}) {
  const id = useId()
  return (
    <div
      data-block="shared/labelled-switch-field"
      className="flex items-start gap-3"
    >
      <Switch
        id={id}
        checked={checked}
        onCheckedChange={onChange}
        aria-describedby={help ? id + "-help" : undefined}
      />
      <div>
        <Label htmlFor={id}>{label}</Label>
        {help && (
          <p id={id + "-help"} className="text-sm text-muted-foreground">
            {help}
          </p>
        )}
      </div>
    </div>
  )
}
