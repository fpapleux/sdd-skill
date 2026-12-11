"use client"

import { Button } from "@/components/ui/button"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Textarea } from "@/components/ui/textarea"
import { Grid } from "@/components/layout"
export function SlideStudio({
  slides,
  selected,
  onSelect,
  onNotes,
  alignment,
}: {
  slides: { id: string; title: string; body: string; notes: string }[]
  selected: string
  onSelect: (id: string) => void
  onNotes: (id: string, text: string) => void
  alignment: "left" | "center"
}) {
  const slide = slides.find((s) => s.id === selected) ?? slides[0]
  return (
    <div data-block="shared/slide-navigator-and-stage">
      <Grid columns="aside-main">
        <Panel title="Slides">
          {slides.map((s, i) => (
            <Button
              variant={slide?.id === s.id ? "secondary" : "outline"}
              className="h-auto justify-start py-4 text-left whitespace-normal"
              key={s.id}
              aria-pressed={slide?.id === s.id}
              onClick={() => onSelect(s.id)}
            >
              {i + 1}. {s.title}
            </Button>
          ))}
        </Panel>
        {slide && (
          <Panel title="Slide stage">
            <article
              className="grid aspect-video content-center gap-3 rounded-lg border-l-(length:--border-heavy) border-primary bg-muted p-6"
              style={{ textAlign: alignment }}
            >
              <h2 className="text-xl font-semibold">{slide.title}</h2>
              <p>{slide.body}</p>
            </article>
            <label className="grid gap-1 text-sm">
              Speaker notes
              <Textarea
                value={slide.notes}
                onChange={(e) => onNotes(slide.id, e.target.value)}
              />
            </label>
          </Panel>
        )}
      </Grid>
    </div>
  )
}
