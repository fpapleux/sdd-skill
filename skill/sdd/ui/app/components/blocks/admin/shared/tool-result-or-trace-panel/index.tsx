"use client"

import { Panel, Facts } from "@/components/blocks/admin/surfaces"
export function TracePanel({
  title,
  step,
  input,
  result,
  duration,
  detail,
}: {
  title: string
  step: string
  input: string
  result: string
  duration: string
  detail: string
}) {
  return (
    <Panel
      id="shared/tool-result-or-trace-panel"
      title={title}
      description={step}
    >
      <Facts
        items={[
          ["Input", input],
          ["Result", result],
          ["Duration", duration],
        ]}
      />
      <details>
        <summary className="cursor-pointer">Execution detail</summary>
        <pre className="mt-2 rounded-md bg-muted p-3 break-words whitespace-pre-wrap">
          {detail}
        </pre>
      </details>
    </Panel>
  )
}
