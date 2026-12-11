"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [environment, setEnvironment] = useState("Sandbox")
  const [version, setVersion] = useState("2026-10")
  const [revoked, revoke] = useState<Record<string, boolean>>({})
  return (
    <Composition
      environment={{
        title: "API configuration",
        children: (
          <>
            <Choice
              label="Environment"
              value={environment}
              onChange={setEnvironment}
              options={["Sandbox", "Production"]}
            />
            <Choice
              label="API version"
              value={version}
              onChange={setVersion}
              options={["2026-10", "2026-04"]}
            />
          </>
        ),
      }}
      credential={{
        name: "preview key",
        lastFour: environment === "Sandbox" ? "A314" : "B618",
        environment,
        version,
        revoked: !!revoked[environment],
        onRevoke: () => revoke({ ...revoked, [environment]: true }),
      }}
    />
  )
}
