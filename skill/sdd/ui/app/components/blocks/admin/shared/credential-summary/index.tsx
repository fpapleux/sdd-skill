"use client"
import { Panel, Facts } from "@/components/blocks/admin/surfaces"
import { Button } from "@/components/ui/button"
export function CredentialSummary({
  name,
  lastFour,
  environment,
  version,
  revoked,
  onRevoke,
}: {
  name: string
  lastFour: string
  environment: string
  version: string
  revoked: boolean
  onRevoke?: () => void
}) {
  return (
    <Panel id="shared/credential-summary" title={name}>
      <Facts
        items={[
          ["Environment", environment],
          ["API version", version],
          ["Key", "•••• " + lastFour.slice(-4)],
          ["State", revoked ? "Revoked" : "Active"],
        ]}
      />
      {onRevoke && (
        <Button variant="outline" disabled={revoked} onClick={onRevoke}>
          Revoke {name}
        </Button>
      )}
    </Panel>
  )
}
