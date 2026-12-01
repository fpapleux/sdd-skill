"use client"

import * as React from "react"
import {
  AlignCenterIcon,
  AlignLeftIcon,
  AlignRightIcon,
  BoldIcon,
  ChevronDownIcon,
  PlusIcon,
} from "lucide-react"

import { Stack } from "@/components/layout"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { ButtonGroup } from "@/components/ui/button-group"
import { Kbd, KbdGroup } from "@/components/ui/kbd"
import { Toggle } from "@/components/ui/toggle"
import { ToggleGroup, ToggleGroupItem } from "@/components/ui/toggle-group"

import { Demo } from "./demo"

export function ActionDemos() {
  return (
    <>
      <Demo name="Button" use="Starts an action. One primary button per view.">
        <Stack direction="row" gap="sm" align="center">
          <Button>
            <PlusIcon data-icon="inline-start" />
            New
          </Button>
          <Button variant="secondary">Secondary</Button>
          <Button variant="outline">Outline</Button>
          <Button variant="ghost">Ghost</Button>
          <Button variant="destructive">Delete</Button>
          <Button variant="link">Link</Button>
        </Stack>
      </Demo>
      <Demo name="Button group" use="Related actions joined together.">
        <ButtonGroup>
          <Button variant="outline">Archive</Button>
          <Button variant="outline">Report</Button>
          <Button variant="outline" size="icon" aria-label="More">
            <ChevronDownIcon />
          </Button>
        </ButtonGroup>
      </Demo>
      <Demo name="Toggle" use="A single on/off button, such as bold.">
        <Toggle aria-label="Bold">
          <BoldIcon />
        </Toggle>
      </Demo>
      <Demo name="Toggle group" use="Two to seven options, one or several on.">
        <ToggleGroup defaultValue={["left"]}>
          <ToggleGroupItem value="left" aria-label="Align left">
            <AlignLeftIcon />
          </ToggleGroupItem>
          <ToggleGroupItem value="center" aria-label="Align center">
            <AlignCenterIcon />
          </ToggleGroupItem>
          <ToggleGroupItem value="right" aria-label="Align right">
            <AlignRightIcon />
          </ToggleGroupItem>
        </ToggleGroup>
      </Demo>
      <Demo name="Badge" use="A short status or count.">
        <Stack direction="row" gap="sm" align="center">
          <Badge>Active</Badge>
          <Badge variant="secondary">Draft</Badge>
          <Badge variant="outline">Archived</Badge>
          <Badge variant="destructive">Failed</Badge>
        </Stack>
      </Demo>
      <Demo name="Kbd" use="A keyboard shortcut.">
        <KbdGroup>
          <Kbd>Ctrl</Kbd>
          <Kbd>K</Kbd>
        </KbdGroup>
      </Demo>
    </>
  )
}
