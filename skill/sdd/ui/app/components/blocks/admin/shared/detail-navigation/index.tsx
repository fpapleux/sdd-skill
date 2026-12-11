"use client"

import { type ReactNode } from "react"
import { Tabs, TabsList, TabsTrigger, TabsContent } from "@/components/ui/tabs"

export function DetailNavigation({
  sections,
}: {
  sections: { label: string; content: ReactNode }[]
}) {
  return (
    <Tabs
      data-block="shared/detail-navigation"
      defaultValue={sections[0]?.label}
    >
      <TabsList>
        {sections.map((s) => (
          <TabsTrigger key={s.label} value={s.label}>
            {s.label}
          </TabsTrigger>
        ))}
      </TabsList>
      {sections.map((s) => (
        <TabsContent key={s.label} value={s.label}>
          {s.content}
        </TabsContent>
      ))}
    </Tabs>
  )
}
