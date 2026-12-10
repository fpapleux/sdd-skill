"use client"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Switch } from "@/components/ui/switch"
export type StudioKind =
  | "illustration"
  | "interface"
  | "board"
  | "photo"
  | "model"
  | "scene"
  | "terrain"
  | "video"
export type StudioObject = { name: string; value: string }
export function useObjects(
  names: string[],
  property: string,
  initial: string,
  choices?: string[]
) {
  const [selected, select] = useState(names[0]),
    [values, save] = useState<Record<string, string>>({})
  const value = values[selected] ?? initial
  return {
    selected,
    select,
    navigator: { items: names, selected, onSelect: select },
    inspector: {
      selection: selected,
      fields: [{ name: property, value, choices }],
      onEdit: (_: string, v: string) => save({ ...values, [selected]: v }),
    },
    objects: names.map((name) => ({ name, value: values[name] ?? initial })),
  }
}
export function StudioStage({
  kind,
  objects,
  selected,
  onSelect,
}: {
  kind: StudioKind
  objects: StudioObject[]
  selected: string
  onSelect: (v: string) => void
}) {
  const property = (name: string) =>
    objects.find((o) => o.name === name)?.value ?? ""
  const fill = (name: string, color: string) =>
    property(name) === "Outline" ? "none" : color
  const opacity = (name: string) => (property(name) === "Soft edge" ? 0.45 : 1)
  const transform = (name: string) => {
    const [x = 0, y = 0, z = 0] = property(name)
      .split(",")
      .map((n) => Number.parseFloat(n) || 0)
    return (
      "translate(" +
      x +
      " " +
      y +
      ") scale(" +
      Math.max(0.25, 1 + z / 100) +
      ")"
    )
  }
  const material = (name: string, fallback: string) =>
    ({
      Clay: "var(--chart-1)",
      Moss: "var(--chart-2)",
      Slate: "var(--chart-3)",
    })[property(name)] ?? fallback
  const height = (name: string, normal: number) =>
    property(name) === "Raise"
      ? normal - 35
      : property(name) === "Flatten"
        ? 145
        : normal
  const threeD = ["model", "scene", "terrain"].includes(kind)
  return (
    <div className="relative mx-auto aspect-[4/3] w-full max-w-xl overflow-hidden rounded-md border-(length:--border-width) bg-background">
      <svg
        viewBox="0 0 300 225"
        aria-hidden="true"
        className="absolute inset-0 h-full w-full"
        preserveAspectRatio="none"
      >
        {(threeD || kind === "photo" || kind === "video") && (
          <>
            <rect
              width="300"
              height="225"
              fill={material("Light", "var(--chart-2)")}
              opacity=".15"
            />
            <path
              d={
                "M0 148 L80 " +
                height("Ridgeline", 64) +
                " L161 " +
                height("Valley", 145) +
                " L213 " +
                height("Basin", 94) +
                " L300 153 V225 H0Z"
              }
              fill={material("Ground", "var(--chart-2)")}
              opacity=".45"
            />
            <path
              d="M0 167 Q80 117 160 152 T300 149 V225 H0Z"
              fill="var(--chart-1)"
              opacity=".45"
            />
          </>
        )}
        {kind === "scene" && (
          <path
            d="M165 160v-69l38 14-38 13"
            fill={material("Marker", "var(--primary)")}
            stroke="var(--foreground)"
          />
        )}
        {threeD &&
          Array.from({ length: 8 }, (_, i) => (
            <g key={i} stroke="var(--border)" strokeWidth="var(--border-width)">
              <path d={"M" + (i * 75 - 170) + " 225 L150 82"} />
              <path d={"M0 " + (150 + i * i * 2) + " H300"} />
            </g>
          ))}
        {kind === "model" && (
          <g stroke="var(--foreground)" strokeWidth="var(--drawing-outline-width)">
            <path
              transform={transform("Cap")}
              d="m105 104 48-25 46 25-48 24z"
              fill="var(--chart-2)"
            />
            <path
              transform={transform("Body")}
              d="m105 104 46 24v54l-46-27z"
              fill="var(--chart-1)"
            />
            <path
              transform={transform("Base")}
              d="m151 128 48-24v51l-48 27z"
              fill="var(--muted)"
            />
          </g>
        )}
        {kind === "illustration" && (
          <>
            <rect
              x="14"
              y="185"
              width="270"
              height="22"
              stroke="var(--chart-3)"
              fill={fill("Ground", "var(--chart-3)")}
              opacity={opacity("Ground")}
            />
            <circle
              cx="169"
              cy="104"
              r="67"
              stroke="var(--chart-2)"
              fill={fill("Sun", "var(--chart-2)")}
              opacity={opacity("Sun")}
            />
            <path
              d="M24 183 L112 49 L209 183Z"
              stroke="var(--chart-1)"
              fill={fill("Triangle", "var(--chart-1)")}
              opacity={opacity("Triangle")}
            />
          </>
        )}
        {kind === "interface" && (
          <>
            <rect
              x="35"
              y="25"
              width="230"
              height="174"
              rx="7"
              stroke="var(--border)"
              fill="var(--muted)"
            />
            <rect
              x="44"
              y="35"
              width={property("Navigation") === "Compact" ? 125 : 212}
              height="22"
              rx="4"
              fill="var(--primary)"
            />
            <rect
              x="45"
              y="67"
              width={property("Hero") === "Compact" ? 55 : 91}
              height="102"
              rx="5"
              fill="var(--chart-2)"
              opacity=".4"
            />
            <path
              transform={
                property("Story card") === "Compact"
                  ? "translate(60 0) scale(.6 1)"
                  : undefined
              }
              d="M146 78h90m-90 14h72m-72 14h84m-84 14h50"
              stroke="var(--muted-foreground)"
              strokeWidth="var(--drawing-heavy-width)"
            />
          </>
        )}
        {kind === "board" && (
          <path
            d="M54 158L152 64L241 156"
            fill="none"
            stroke="var(--primary)"
            strokeDasharray="5 4"
          />
        )}
      </svg>
      {objects.map((o, i) => (
        <button
          key={o.name}
          type="button"
          className="absolute max-w-[43%] -translate-x-1/2 -translate-y-1/2 truncate rounded border-(length:--border-width) bg-background/(--opacity-90) px-2 py-1 text-(length:--size-relative-small) aria-pressed:border-primary aria-pressed:ring-(length:--ring-width-strong) aria-pressed:ring-ring"
          style={{
            left: (i % 3 === 0 ? 23 : i % 3 === 1 ? 52 : 78) + "%",
            top: (i % 2 === 0 ? 69 : 33) + "%",
          }}
          aria-pressed={o.name === selected}
          onClick={() => onSelect(o.name)}
        >
          {o.name}
          {o.value && <small className="block truncate">{o.value}</small>}
        </button>
      ))}
    </div>
  )
}
export function useReviewPreview() {
  const [comments, update] = useState<Record<string, string[]>>({}),
    [approved, mark] = useState<Record<string, boolean>>({})
  return (subject: string) => ({
    subject,
    comments: comments[subject] ?? [],
    onComment: (v: string) =>
      update({ ...comments, [subject]: [...(comments[subject] ?? []), v] }),
    approved: !!approved[subject],
    onApprove: () => mark({ ...approved, [subject]: true }),
  })
}
export function useSheets() {
  const [sheets, update] = useState([
      {
        name: "Budget",
        rows: [
          ["Item", "Units"],
          ["Paper", "140"],
          ["Ink", "68"],
        ],
      },
      {
        name: "Actuals",
        rows: [
          ["Item", "Units"],
          ["Paper", "112"],
          ["Ink", "45"],
        ],
      },
    ]),
    [emphasize, bold] = useState(false)
  function onEdit(name: string, row: number, column: number, value: string) {
    update(
      sheets.map((s) =>
        s.name === name
          ? {
              ...s,
              rows: s.rows.map((r, i) =>
                i === row ? r.map((v, k) => (k === column ? value : v)) : r
              ),
            }
          : s
      )
    )
  }
  const [activeSheet, onSheetChange] = useState("Budget")
  function onTool(tool: string) {
    if (tool === "Toggle bold") {
      bold(!emphasize)
      return
    }
    update(
      sheets.map((s) =>
        s.name !== activeSheet
          ? s
          : {
              ...s,
              rows:
                tool === "Add row"
                  ? [
                      ...s.rows,
                      Array.from({ length: s.rows[0].length }, () => ""),
                    ]
                  : s.rows.map((r) => [...r, ""]),
            }
      )
    )
  }
  return {
    sheet: { sheets, onEdit, emphasize, activeSheet, onSheetChange },
    onTool,
  }
}
export function Mixer({ channels }: { channels: string[] }) {
  const [levels, setLevels] = useState<Record<string, number>>({}),
    [mute, setMute] = useState<Record<string, boolean>>({})
  return (
    <Panel title="Channel mixer">
      {channels.map((c) => (
        <div key={c} className="grid gap-2">
          <label>
            {c} gain · {levels[c] ?? 65}%
            <input
              className="block w-full"
              type="range"
              min="0"
              max="100"
              value={levels[c] ?? 65}
              onChange={(e) =>
                setLevels({ ...levels, [c]: Number(e.target.value) })
              }
            />
          </label>
          <meter
            aria-label={c + " preview level"}
            min="0"
            max="100"
            value={mute[c] ? 0 : (levels[c] ?? 65)}
          />
          <label className="flex items-center gap-2">
            <Switch
              checked={!!mute[c]}
              onCheckedChange={(v) => setMute({ ...mute, [c]: v })}
            />
            Mute {c}
          </label>
        </div>
      ))}
    </Panel>
  )
}
export function DataView({
  view,
  records,
  showOwner,
}: {
  view: string
  records: { name: string; owner: string; stage: string; due: string }[]
  showOwner: boolean
}) {
  const [selected, select] = useState("")
  const row = (name: string) => (
    <Button
      size="sm"
      variant="link"
      aria-pressed={selected === name}
      onClick={() => select(name)}
    >
      {name}
    </Button>
  )
  return (
    <>
      {view === "Table" ? (
        <table className="w-full text-left text-sm">
          <thead>
            <tr>
              <th>Title</th>
              <th>Stage</th>
              {showOwner && <th>Owner</th>}
            </tr>
          </thead>
          <tbody>
            {records.map((r) => (
              <tr key={r.name}>
                <td>{row(r.name)}</td>
                <td>{r.stage}</td>
                {showOwner && <td>{r.owner}</td>}
              </tr>
            ))}
          </tbody>
        </table>
      ) : view === "Board" ? (
        <div className="grid gap-2 sm:grid-cols-2">
          {["Draft", "Review"].map((s) => (
            <section className="rounded border-(length:--border-width) p-3" key={s}>
              <h3>{s}</h3>
              {records
                .filter((r) => r.stage === s)
                .map((r) => (
                  <div key={r.name}>
                    {row(r.name)}
                    {showOwner && <small>{r.owner}</small>}
                  </div>
                ))}
            </section>
          ))}
        </div>
      ) : (
        <ol className="grid gap-2 border-l-(length:--border-width) pl-3">
          {records.map((r) => (
            <li key={r.name}>
              {r.due} · {row(r.name)}
              {showOwner && <small>{r.owner}</small>}
            </li>
          ))}
        </ol>
      )}
      {records.some((r) => r.name === selected) && (
        <p role="status">
          {selected} · {records.find((r) => r.name === selected)?.due}
        </p>
      )}
    </>
  )
}
