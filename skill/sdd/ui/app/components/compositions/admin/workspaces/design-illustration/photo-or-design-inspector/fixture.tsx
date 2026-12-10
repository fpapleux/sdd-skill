"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
import { StudioStage } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const [exposure, setExposure] = useState(100)
  const [preset, setPreset] = useState("Natural")

  return (
    <Composition
      preview={{
        title: "Landscape proof",
        children: (
          <div
            style={{
              filter:
                "brightness(" +
                exposure +
                "%) saturate(" +
                (preset === "Monochrome" ? 0 : preset === "Vivid" ? 1.8 : 1) +
                ")",
            }}
          >
            <StudioStage
              kind="photo"
              objects={[]}
              selected=""
              onSelect={() => {}}
            />
          </div>
        ),
      }}
      edits={{
        title: "Exposure",
        children: (
          <label>
            Brightness · {exposure}%
            <input
              aria-label="Brightness"
              className="block w-full"
              type="range"
              min="50"
              max="150"
              value={exposure}
              onChange={(e) => setExposure(Number(e.target.value))}
            />
          </label>
        ),
      }}
      presets={{
        title: "Preset",
        children: (
          <Choice
            label="Preset"
            options={["Natural", "Vivid", "Monochrome"]}
            value={preset}
            onChange={setPreset}
          />
        ),
      }}
    />
  )
}
