"use client"
import { Composition } from "./index"
import { Preference } from "@/components/compositions/admin/ai-preview"
export default function Fixture() {
  return (
    <Composition
      installed={{
        title: "Installed skills",
        children: <Preference label="Enable citation audit" />,
      }}
      recent={{
        title: "Recently added",
        children: <Preference label="Enable brief builder" />,
      }}
    />
  )
}
