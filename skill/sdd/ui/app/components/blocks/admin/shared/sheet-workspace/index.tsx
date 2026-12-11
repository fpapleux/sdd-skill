"use client"

import { useState } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Input } from "@/components/ui/input"
import { Button } from "@/components/ui/button"
export type SheetData = { name: string; rows: string[][] }
function column(index: number): string {
  return (
    (index >= 26 ? column(Math.floor(index / 26) - 1) : "") +
    String.fromCharCode(65 + (index % 26))
  )
}
export function SheetWorkspace({
  title,
  sheets,
  onEdit,
  emphasize = false,
  activeSheet,
  onSheetChange,
}: {
  title: string
  sheets: SheetData[]
  onEdit: (sheet: string, row: number, column: number, value: string) => void
  emphasize?: boolean
  activeSheet?: string
  onSheetChange?: (name: string) => void
}) {
  const [tab, setTab] = useState(sheets[0]?.name),
    [cell, select] = useState([0, 0]),
    [zoom, setZoom] = useState(100)
  const sheet =
      sheets.find((s) => s.name === (activeSheet ?? tab)) ?? sheets[0],
    value = sheet?.rows[cell[0]]?.[cell[1]]
  return (
    <Panel id="shared/sheet-workspace" title={title}>
      {sheet && (
        <>
          <label className="grid gap-1 text-sm">
            {column(cell[1]) + (cell[0] + 1)} · Cell value
            <Input
              aria-label="Formula or cell value"
              disabled={value === undefined}
              value={value ?? ""}
              onChange={(e) =>
                onEdit(sheet.name, cell[0], cell[1], e.target.value)
              }
            />
          </label>
          <div className="overflow-x-auto">
            <table
              className="w-full border-collapse text-left"
              style={{ fontSize: zoom + "%" }}
            >
              <thead>
                <tr>
                  <th scope="col">Row</th>
                  {Array.from(
                    { length: Math.max(0, ...sheet.rows.map((r) => r.length)) },
                    (_, i) => (
                      <th key={i} scope="col" className="bg-muted px-2">
                        {column(i)}
                      </th>
                    )
                  )}
                </tr>
              </thead>
              <tbody>
                {sheet.rows.map((r, i) => (
                  <tr key={i}>
                    <th scope="row" className="bg-muted px-2">
                      {i + 1}
                    </th>
                    {r.map((v, k) => (
                      <td key={k} className="border-(length:--border-width)">
                        <button
                          className={
                            (emphasize ? "font-bold " : "") +
                            "w-full px-3 py-2 text-left aria-pressed:bg-accent"
                          }
                          type="button"
                          aria-label={column(k) + (i + 1) + ": " + v}
                          aria-pressed={cell[0] === i && cell[1] === k}
                          onClick={() => select([i, k])}
                        >
                          {v || " "}
                        </button>
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            {sheets.map((s) => (
              <Button
                size="sm"
                variant={sheet === s ? "secondary" : "ghost"}
                aria-pressed={sheet === s}
                key={s.name}
                onClick={() => {
                  setTab(s.name)
                  onSheetChange?.(s.name)
                  select([0, 0])
                }}
              >
                {s.name}
              </Button>
            ))}
            <label className="ml-auto">
              Zoom{" "}
              <select
                aria-label="Zoom"
                value={zoom}
                onChange={(e) => setZoom(Number(e.target.value))}
              >
                {[75, 100, 125, 150].map((z) => (
                  <option key={z} value={z}>
                    {z}%
                  </option>
                ))}
              </select>
            </label>
          </div>
        </>
      )}
    </Panel>
  )
}
