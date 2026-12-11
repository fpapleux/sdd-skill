"use client"

import { useState } from "react"
import { Panel, Choice } from "@/components/blocks/admin/surfaces"
import { Button } from "@/components/ui/button"
export function VersionReview({
  title,
  versions,
  onRestore,
}: {
  title: string
  versions: { name: string; before: string; after: string }[]
  onRestore: (version: string) => void
}) {
  const [selected, select] = useState(versions[0]?.name)
  const v = versions.find((v) => v.name === selected) ?? versions[0]
  return (
    <Panel id="shared/version-and-change-review" title={title}>
      <Choice
        label="Revision"
        value={v?.name ?? ""}
        options={versions.map((v) => v.name)}
        onChange={select}
      />
      {v && (
        <>
          <del className="text-muted-foreground">{v.before}</del>
          <ins>{v.after}</ins>
          <Button onClick={() => onRestore(v.name)}>Use this revision</Button>
        </>
      )}
    </Panel>
  )
}
