"use client"

import { useState } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Button } from "@/components/ui/button"
export function EvidenceComparison({
  title,
  sources,
  claims,
}: {
  title: string
  sources: string[]
  claims: { name: string; findings: { summary: string; reference: string }[] }[]
}) {
  const [reference, select] = useState("")
  return (
    <Panel id="shared/evidence-comparison" title={title}>
      <div className="overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead>
            <tr>
              {["Claim", ...sources].map((s) => (
                <th key={s} className="p-2">
                  {s}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {claims.map((c) => (
              <tr key={c.name} className="border-t-(length:--border-width)">
                <th scope="row" className="p-2">
                  {c.name}
                </th>
                {c.findings.map((f, i) => (
                  <td key={sources[i]} className="p-2">
                    <Button
                      variant="link"
                      className="h-auto whitespace-normal"
                      onClick={() => select(f.reference)}
                    >
                      {f.summary}
                    </Button>
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p role="status">{reference}</p>
    </Panel>
  )
}
