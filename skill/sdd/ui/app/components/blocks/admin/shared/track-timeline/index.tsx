"use client"

import { useEffect, useState } from "react"
import { Button } from "@/components/ui/button"
import { Panel } from "@/components/blocks/admin/surfaces"
export type TimelineTrack = {
  name: string
  clips: { id: string; name: string; start: number; end: number }[]
}
export function TrackTimeline({
  title,
  tracks,
  duration,
  selected,
  onSelect,
  onSeek,
  position,
}: {
  title: string
  tracks: TimelineTrack[]
  duration: number
  position: number
  selected: string
  onSelect: (id: string) => void
  onSeek: (v: number) => void
}) {
  const [playing, play] = useState(false)
  useEffect(() => {
    if (!playing) return
    const timer = window.setTimeout(() => {
      if (position >= duration) {
        play(false)
        return
      }
      onSeek(Math.min(duration, position + 1))
    }, 1000)
    return () => clearTimeout(timer)
  }, [playing, position, onSeek, duration])
  return (
    <Panel id="shared/track-timeline" title={title}>
      <div className="flex items-center gap-3">
        <Button
          variant="outline"
          onClick={() => {
            if (!playing && position >= duration) onSeek(0)
            play(!playing)
          }}
        >
          {playing ? "Pause" : "Play"}
        </Button>
        <output>
          {position} s / {duration} s
        </output>
      </div>
      <label className="grid gap-1 text-sm">
        Playhead
        <input
          type="range"
          min="0"
          max={duration}
          value={position}
          onChange={(e) => onSeek(Number(e.target.value))}
        />
      </label>
      <div className="flex justify-between text-xs">
        <span>0 s</span>
        <span>{duration / 2} s</span>
        <span>{duration} s</span>
      </div>
      {tracks.map((track) => (
        <div key={track.name}>
          <small>{track.name}</small>
          <div className="relative h-12 rounded-md bg-muted">
            {track.clips.map((c) => (
              <button
                type="button"
                key={c.id}
                className="absolute inset-y-1 truncate rounded border-(length:--border-width) bg-background px-1 text-xs aria-pressed:border-primary aria-pressed:bg-accent"
                style={{
                  left: (100 * c.start) / duration + "%",
                  width: (100 * (c.end - c.start)) / duration + "%",
                }}
                aria-pressed={selected === c.id}
                onClick={() => {
                  onSelect(c.id)
                  onSeek(c.start)
                }}
              >
                {c.name}
              </button>
            ))}
            <span
              aria-hidden="true"
              className="pointer-events-none absolute inset-y-0 border-l-(length:--border-width) border-primary"
              style={{ left: (100 * position) / duration + "%" }}
            />
          </div>
        </div>
      ))}
    </Panel>
  )
}
