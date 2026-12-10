"use client"

import { useState } from "react"
import { Panel, Choice } from "@/components/blocks/admin/surfaces"
import { Button } from "@/components/ui/button"
import { Textarea } from "@/components/ui/textarea"
export type Submission = { text: string; model: string; context: string }
export function Composer({
  title,
  models,
  contexts,
  draft,
  onDraft,
  onSend,
}: {
  title: string
  models: string[]
  contexts: string[]
  draft: string
  onDraft: (v: string) => void
  onSend: (submission: Submission) => void
}) {
  const [chosenModel, setModel] = useState(models[0]),
    [chosenContext, setContext] = useState(contexts[0])
  const model = models.includes(chosenModel) ? chosenModel : (models[0] ?? "")
  const context = contexts.includes(chosenContext)
    ? chosenContext
    : (contexts[0] ?? "")
  return (
    <Panel id="shared/composer" title={title}>
      <form
        className="grid gap-3"
        onSubmit={(e) => {
          e.preventDefault()
          if (draft.trim()) {
            onSend({ text: draft.trim(), model, context })
            onDraft("")
          }
        }}
      >
        <label className="grid gap-2 text-sm">
          Prompt
          <Textarea value={draft} onChange={(e) => onDraft(e.target.value)} />
        </label>
        <div className="flex flex-wrap items-end gap-3">
          <Choice
            label="Model"
            options={models}
            value={model}
            onChange={setModel}
          />
          <Choice
            label="Context"
            options={contexts}
            value={context}
            onChange={setContext}
          />
          <Button type="submit" disabled={!draft.trim()}>
            Send prompt
          </Button>
        </div>
      </form>
    </Panel>
  )
}
