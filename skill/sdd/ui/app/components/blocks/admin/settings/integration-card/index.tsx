"use client"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
export function IntegrationCard({
  name,
  details,
  connected,
  onToggle,
}: {
  name: string
  details: string
  connected: boolean
  onToggle: () => void
}) {
  return (
    <Panel id="settings/integration-card" title={name} description={details}>
      <Badge variant="outline">{connected ? "Connected" : "Available"}</Badge>
      <Button onClick={onToggle}>
        {connected ? "Disconnect" : "Connect"} {name}
      </Button>
    </Panel>
  )
}
