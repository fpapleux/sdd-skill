"use client"
import { LabelledSwitchField } from "@/components/blocks/admin/shared/labelled-switch-field"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Button } from "@/components/ui/button"
export function PreferenceGroup({
  title,
  preferences,
  onChange,
  onSave,
  feedback,
}: {
  title: string
  preferences: { id: string; label: string; help: string; enabled: boolean }[]
  onChange: (id: string, value: boolean) => void
  onSave: () => void
  feedback?: string
}) {
  return (
    <Panel id="settings/preference-group" title={title}>
      {preferences.map((p) => (
        <LabelledSwitchField
          key={p.id}
          label={p.label}
          help={p.help}
          checked={p.enabled}
          onChange={(value) => onChange(p.id, value)}
        />
      ))}
      <Button onClick={onSave}>Save preferences</Button>
      <span role="status">{feedback}</span>
    </Panel>
  )
}
