"use client"

import { type ReactNode } from "react"
import { Input } from "@/components/ui/input"

import { Tabs, TabsList, TabsTrigger, TabsContent } from "@/components/ui/tabs"
import { Choice } from "@/components/blocks/admin/surfaces"
export function ListToolbar({
  label,
  query,
  onQuery,
  children,
}: {
  label: string
  query: string
  onQuery: (q: string) => void
  children?: ReactNode
}) {
  return (
    <div
      data-block="shared/list-toolbar"
      className="flex flex-wrap items-end gap-3"
    >
      <label className="grid flex-1 gap-1 text-xs text-muted-foreground">
        {label}
        <Input
          type="search"
          value={query}
          onChange={(e) => onQuery(e.target.value)}
        />
      </label>
      {children}
    </div>
  )
}

export type CollectionControlsProps = {
  stages: string[]
  stage: string
  onStage: (v: string) => void
  query: string
  onQuery: (v: string) => void
  filter: string
  options: string[]
  onFilter: (v: string) => void
  date: string
  onDate: (v: string) => void
  count: number
  children?: ReactNode
}

export function CollectionControls({
  stages,
  stage,
  onStage,
  query,
  onQuery,
  filter,
  options,
  onFilter,
  date,
  onDate,
  count,
  children,
  entity,
  dimension,
  blockId,
}: CollectionControlsProps & {
  entity: string
  dimension: string
  blockId: string
}) {
  return (
    <Tabs
      data-block={blockId}
      value={stage}
      onValueChange={(v) => onStage(String(v))}
    >
      <TabsList
        aria-label={entity + " collections"}
        className="max-w-full flex-wrap group-data-horizontal/tabs:h-auto"
      >
        {stages.map((s) => (
          <TabsTrigger key={s} value={s}>
            {s}
          </TabsTrigger>
        ))}
      </TabsList>
      <TabsContent value={stage} className="grid gap-3">
        <ListToolbar label={"Search " + entity} query={query} onQuery={onQuery}>
          <Choice
            label={dimension}
            options={options}
            value={filter}
            onChange={onFilter}
          />
          <label className="grid gap-1 text-xs text-muted-foreground">
            Since
            <Input
              type="date"
              value={date}
              onChange={(e) => onDate(e.target.value)}
            />
          </label>
          {children}
        </ListToolbar>
        <span className="text-xs text-muted-foreground" role="status">
          {count} {count === 1 ? entity.slice(0, -1) : entity}
        </span>
      </TabsContent>
    </Tabs>
  )
}
