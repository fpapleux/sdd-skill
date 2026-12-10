"use client"
import { useId, useState } from "react"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { Grid, Stack } from "@/components/layout"
import { Panel, Choice, Facts } from "@/components/blocks/admin/surfaces"
import { ResultsTable } from "@/components/blocks/admin/shared/results-table"
import { ListToolbar } from "@/components/blocks/admin/shared/list-toolbar"
import { RecordCard } from "@/components/blocks/admin/shared/record-card"
import { RowActions } from "@/components/blocks/admin/shared/record-row-actions"
import type { Column } from "@/components/patterns"
export type CatalogRecord = {
  id: string
  name: string
  status: string
  facts: [string, string][]
  description: string
  sortValues?: Record<string, number | string>
  date?: string
}
type RecordsProps = {
  title: string
  records: CatalogRecord[]
  identityLabel: string
  detailActionLabel?: string
  filterDate?: boolean
}
export function RecordCollection({
  title,
  records,
  identityLabel,
  filterDate = false,
  detailActionLabel,
  mode = "table",
}: RecordsProps & { mode?: "table" | "cards" }) {
  const [query, setQuery] = useState(""),
    [status, setStatus] = useState("All"),
    [date, setDate] = useState(""),
    [sort, setSort] = useState({ key: "", direction: 1 }),
    [open, setOpen] = useState("")
  const key = useId(),
    labels = records[0]?.facts.map((f) => f[0]) ?? []
  function field(r: CatalogRecord, k: string) {
    return k === identityLabel
      ? r.name
      : k === "Status"
        ? r.status
        : (r.facts.find((f) => f[0] === k)?.[1] ?? "")
  }
  const visible = records
    .filter(
      (r) =>
        (status === "All" || r.status === status) &&
        (!date || !filterDate || r.date === date) &&
        [r.name, r.id, r.status, ...r.facts.map((f) => f[1])]
          .join(" ")
          .toLowerCase()
          .includes(query.toLowerCase())
    )
    .sort((a, b) =>
      sort.key
        ? String(a.sortValues?.[sort.key] ?? field(a, sort.key)).localeCompare(
            String(b.sortValues?.[sort.key] ?? field(b, sort.key)),
            "en",
            {
              numeric: true,
            }
          ) * sort.direction
        : 0
    )
  const columns: Column<CatalogRecord>[] = [
    identityLabel,
    ...labels,
    "Status",
  ].map((k) => ({
    key: k,
    header: k,
    onSort: () =>
      setSort({
        key: k,
        direction: sort.key === k ? -sort.direction : 1,
      }),
    sortDirection:
      sort.key !== k
        ? "none"
        : sort.direction === 1
          ? "ascending"
          : "descending",
    cell: (r) =>
      k === identityLabel ? (
        <Button
          variant="link"
          size="sm"
          onClick={() => setOpen(open === r.id ? "" : r.id)}
        >
          {r.name}
        </Button>
      ) : k === "Status" ? (
        <Badge variant="outline">{r.status}</Badge>
      ) : (
        field(r, k)
      ),
  }))
  if (detailActionLabel)
    columns.push({
      key: "actions",
      header: "Actions",
      align: "end",
      cell: (r) => (
        <RowActions
          label={"Actions for " + r.name}
          actions={[{ name: detailActionLabel, run: () => setOpen(r.id) }]}
        />
      ),
    })
  const chosen = visible.find((r) => r.id === open)
  return (
    <Panel title={title}>
      <ListToolbar
        label={"Search " + title.toLowerCase()}
        query={query}
        onQuery={setQuery}
      >
        <Choice
          label="Status filter"
          options={["All", ...new Set(records.map((r) => r.status))]}
          value={status}
          onChange={setStatus}
        />
        {filterDate && (
          <label className="grid gap-1 text-xs">
            Date
            <input
              type="date"
              value={date}
              onChange={(e) => setDate(e.target.value)}
            />
          </label>
        )}
      </ListToolbar>
      {mode === "cards" ? (
        <Grid columns="three">
          {visible.map((r) => (
            <RecordCard
              key={r.id}
              name={r.name}
              href={"#" + key + r.id}
              status={r.status}
              facts={r.facts}
              action={
                <details>
                  <summary className="cursor-pointer text-xs">Details</summary>
                  <p id={key + r.id}>{r.description}</p>
                </details>
              }
            />
          ))}
        </Grid>
      ) : (
        <ResultsTable<CatalogRecord>
          rows={visible}
          rowKey={(r) => r.id}
          columns={columns}
        />
      )}
      {mode === "cards" && !visible.length && <p>No matching records.</p>}
      {chosen && (
        <Panel title={chosen.name} description={chosen.description}>
          <Facts items={chosen.facts} />
        </Panel>
      )}
    </Panel>
  )
}
export function FactPanel({
  title,
  facts,
  description,
}: {
  title: string
  facts: [string, string][]
  description?: string
}) {
  return (
    <Panel title={title} description={description}>
      <Facts items={facts} />
    </Panel>
  )
}
export function EditableChecklist({
  title,
  items,
}: {
  title: string
  items: { label: string; done: boolean }[]
}) {
  const [checked, set] = useState(items.map((i) => i.done))
  return (
    <Panel
      title={title}
      description={
        checked.filter(Boolean).length + " of " + items.length + " complete"
      }
    >
      <Stack>
        {items.map((i, n) => (
          <label key={i.label} className="flex items-center gap-2">
            <input
              type="checkbox"
              checked={checked[n]}
              onChange={(e) =>
                set(checked.map((v, k) => (k === n ? e.target.checked : v)))
              }
            />
            {i.label}
          </label>
        ))}
      </Stack>
    </Panel>
  )
}
