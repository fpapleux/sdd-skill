"use client"
import { useState } from "react"
import type { Submission } from "@/components/blocks/admin/shared/composer"
import { LabelledSwitchField } from "@/components/blocks/admin/shared/labelled-switch-field"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
export function Preference({ label }: { label: string }) {
  const [checked, setChecked] = useState(false)
  return (
    <LabelledSwitchField
      label={label}
      checked={checked}
      onChange={setChecked}
    />
  )
}
export function useChatPreview(initial: string, context: string) {
  const [draft, onDraft] = useState(""),
    [messages, update] = useState([
      { id: "intro", author: "Studio", time: "09:30", text: initial },
    ])
  function onSend({ text, model, context }: Submission) {
    update((previous) => [
      ...previous,
      { id: String(previous.length), author: "You", time: "Just now", text },
      {
        id: String(previous.length + 1),
        author: "Fixture receipt",
        time: "Just now",
        text: "Prompt queued locally · " + model + " · " + context,
      },
    ])
  }
  return {
    messages,
    composer: {
      draft,
      onDraft,
      onSend,
      models: ["Studio small", "Studio large"],
      contexts: [...new Set([context, "No attachment"])],
    },
  }
}
export const revisions = [
  {
    name: "Editorial pass",
    before: "Publish after review.",
    after: "Publish once the editor signs off.",
  },
  {
    name: "Working draft",
    before: "Draft in progress.",
    after: "Publish after review.",
  },
]
const stages = [
  {
    id: "collect",
    name: "Collect references",
    detail: "Read the two approved source notes.",
    input: "Source notebook",
    result: "2 references indexed",
    duration: "0.8 s",
  },
  {
    id: "review",
    name: "Review draft",
    detail: "The editor checks both citations before publishing.",
    input: "Draft with two citations",
    result: "Waiting for editor approval",
    duration: "1.2 s",
  },
]
export function useRunPreview() {
  const [selected, select] = useState("review"),
    [approved, decide] = useState(false)
  const active = stages.find((s) => s.id === selected) ?? stages[0],
    steps = stages.map((s) => ({
      ...s,
      status: s.id === "collect" || approved ? "Complete" : "Awaiting review",
      result:
        s.id === "review" && approved ? "Editor approved the draft" : s.result,
      decision: s.id === "review" && !approved ? "Approve draft" : undefined,
    }))
  return {
    selected,
    select,
    steps,
    approve: (id: string) => {
      if (id === "review") decide(true)
    },
    trace: {
      title: "Execution detail",
      step: active.name,
      input: active.input,
      result: steps.find((s) => s.id === active.id)!.result,
      duration: active.duration,
      detail: active.detail,
    },
  }
}
export function ModelTable({
  selected,
  onSelect,
}: {
  selected: string
  onSelect: (v: string) => void
}) {
  const [query, search] = useState("")
  return (
    <>
      <Input
        type="search"
        aria-label="Search models"
        value={query}
        onChange={(e) => search(e.target.value)}
      />
      <table className="w-full text-left text-sm">
        <thead>
          <tr>
            <th>Model</th>
            <th>Context</th>
            <th>Use</th>
          </tr>
        </thead>
        <tbody>
          {[
            ["Studio small", "8k", "Drafting"],
            ["Studio large", "32k", "Synthesis"],
          ]
            .filter((m) =>
              m.join(" ").toLowerCase().includes(query.toLowerCase())
            )
            .map((m) => (
              <tr key={m[0]}>
                <td>
                  <Button
                    variant="link"
                    aria-pressed={selected === m[0]}
                    onClick={() => onSelect(m[0])}
                  >
                    {m[0]}
                  </Button>
                </td>
                <td>{m[1]}</td>
                <td>{m[2]}</td>
              </tr>
            ))}
        </tbody>
      </table>
    </>
  )
}
