"use client"
import { useState } from "react"
import { Form, FormField } from "@/components/patterns"
import { Input } from "@/components/ui/input"
import { Button } from "@/components/ui/button"
import { Panel, Choice } from "@/components/blocks/admin/surfaces"
import { ListToolbar } from "@/components/blocks/admin/shared/list-toolbar"
import { StageBoard } from "@/components/blocks/admin/shared/stage-board"
import { ScheduleWorkspace } from "@/components/blocks/admin/shared/calendar-or-timeline-workspace"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { RepeatingFields } from "@/components/blocks/admin/shared/repeating-field-group"
export type Task = {
  id: string
  title: string
  due: string
  done: boolean
  important: boolean
  subtasks: { id: string; title: string; done: boolean }[]
}
export function TaskCollection({
  tasks,
  onChange,
  today,
  week,
}: {
  tasks: Task[]
  onChange: (tasks: Task[]) => void
  today: string
  week: string
}) {
  const [view, setView] = useState("List"),
    [scope, setScope] = useState("All"),
    [query, setQuery] = useState("")
  const filtered = tasks.filter(
    (t) =>
      t.title.toLowerCase().includes(query.toLowerCase()) &&
      (scope === "All" ||
        (scope === "Today" && t.due === today) ||
        (scope === "Upcoming" && t.due > today) ||
        (scope === "Important" && t.important))
  )
  function update(id: string, patch: Partial<Task>) {
    onChange(tasks.map((t) => (t.id === id ? { ...t, ...patch } : t)))
  }
  function row(t: Task) {
    return (
      <div
        className="grid gap-2 rounded-md border-(length:--border-width) p-3"
        draggable={view === "Board"}
        onDragStart={(e) => e.dataTransfer.setData("text/plain", t.id)}
      >
        <label>
          <input
            type="checkbox"
            checked={t.done}
            onChange={() => update(t.id, { done: !t.done })}
          />{" "}
          {t.title}
        </label>
        <span className="text-xs text-muted-foreground">
          {t.due}
          {t.important ? " · Important" : ""}
        </span>
        {t.subtasks.map((s) => (
          <label key={s.id} className="pl-4 text-sm">
            <input
              type="checkbox"
              checked={s.done}
              onChange={() =>
                update(t.id, {
                  subtasks: t.subtasks.map((v) =>
                    v.id === s.id ? { ...v, done: !v.done } : v
                  ),
                })
              }
            />{" "}
            {s.title}
          </label>
        ))}
      </div>
    )
  }
  return (
    <Panel title="Tasks">
      <ListToolbar label="Search tasks" query={query} onQuery={setQuery}>
        <Choice
          label="Scope"
          options={["All", "Today", "Upcoming", "Important"]}
          value={scope}
          onChange={setScope}
        />
        <Choice
          label="Task view"
          options={["List", "Board", "Calendar"]}
          value={view}
          onChange={setView}
        />
      </ListToolbar>
      {view === "Calendar" ? (
        <ScheduleWorkspace
          title="Due dates"
          mode="calendar"
          week={week}
          items={filtered.map((t) => ({
            id: t.id,
            label: t.title,
            start: t.due,
            end: t.due,
            context: t.done ? "Complete" : "Open",
          }))}
        />
      ) : view === "Board" ? (
        <StageBoard
          stages={["Open", "Complete"]}
          rows={filtered}
          stageOf={(t) => (t.done ? "Complete" : "Open")}
          keyOf={(t) => t.id}
          renderCard={row}
          action={(stage) => (
            <span
              className="block rounded border-(length:--border-width) border-dashed p-2 text-xs"
              onDragOver={(e) => e.preventDefault()}
              onDrop={(e) => {
                e.preventDefault()
                update(e.dataTransfer.getData("text/plain"), {
                  done: stage === "Complete",
                })
              }}
            >
              Drop in {stage}
            </span>
          )}
        />
      ) : filtered.length ? (
        filtered.map((t) => <div key={t.id}>{row(t)}</div>)
      ) : (
        <p>No matching tasks.</p>
      )}
    </Panel>
  )
}
export function TaskEditor({
  onSave,
}: {
  onSave: (task: { title: string; due: string; subtasks: string[] }) => void
}) {
  const [fields, setFields] = useState<{ id: string; title: string }[]>([])
  return (
    <FormSection title="Task details">
      <Form
        submitLabel="Save task"
        action={async (_, data) => {
          const title = String(data.get("title") ?? "").trim(),
            due = String(data.get("due") ?? "")
          const errors: Record<string, string> = {}
          if (!title) errors.title = "Enter a task title"
          if (!due) errors.due = "Enter a due date"
          for (const subtask of fields)
            if (!subtask.title.trim())
              errors[subtask.id] = "Enter a subtask title"
          if (Object.keys(errors).length) return { errors }
          onSave({ title, due, subtasks: fields.map((s) => s.title.trim()) })
          return { ok: true }
        }}
      >
        <FormField name="title" label="Task title">
          <Input required />
        </FormField>
        <FormField name="due" label="Due date">
          <Input required type="date" />
        </FormField>
        <RepeatingFields
          items={fields.map((s, i) => ({
            ...s,
            label: "subtask " + (i + 1),
            field: (
              <FormField name={s.id} label={"Subtask " + (i + 1)}>
                <Input
                  required
                  value={s.title}
                  onChange={(e) =>
                    setFields(
                      fields.map((v) =>
                        v.id === s.id ? { ...v, title: e.target.value } : v
                      )
                    )
                  }
                />
              </FormField>
            ),
          }))}
          addLabel="Add subtask"
          onAdd={() =>
            setFields([...fields, { id: crypto.randomUUID(), title: "" }])
          }
          onRemove={(id) => setFields(fields.filter((s) => s.id !== id))}
        />
      </Form>
    </FormSection>
  )
}
export function RecoverableTasks({
  items,
  onRestore,
}: {
  items: { id: string; title: string; removed: string }[]
  onRestore: (id: string) => void
}) {
  return (
    <Panel title="Deleted tasks">
      {items.map((t) => (
        <div key={t.id} className="flex items-center justify-between">
          <div>
            <strong>{t.title}</strong>
            <p>{t.removed}</p>
          </div>
          <Button onClick={() => onRestore(t.id)}>Restore {t.title}</Button>
        </div>
      ))}
      {!items.length && <p>No deleted tasks.</p>}
    </Panel>
  )
}
export function NotificationCenter({
  items,
  onRead,
}: {
  items: { id: string; title: string; context: string; read: boolean }[]
  onRead: (id: string) => void
}) {
  const [filter, set] = useState("All")
  const visible = items.filter((i) => filter === "All" || !i.read)
  return (
    <Panel
      title="Inbox"
      action={
        <Choice
          label="Message status"
          value={filter}
          onChange={set}
          options={["All", "Unread"]}
        />
      }
    >
      {visible.map((i) => (
        <div key={i.id} className="grid gap-1 border-b-(length:--border-width) pb-3">
          <strong>{i.title}</strong>
          <p>{i.context}</p>
          <Button
            variant="outline"
            disabled={i.read}
            onClick={() => onRead(i.id)}
          >
            {i.read ? "Read" : "Mark as read"}
          </Button>
        </div>
      ))}
      {!visible.length && <p>No unread notifications.</p>}
    </Panel>
  )
}
