"use client"

import { type ReactNode } from "react"
import { Button } from "@/components/ui/button"
import { Milestones } from "@/components/blocks/admin/shared/progress-milestones"

export function StepNavigation({
  steps,
  step,
  onStep,
  onFinish,
  finish,
  canAdvance = true,
  children,
}: {
  steps: string[]
  step: number
  onStep: (n: number) => void
  onFinish: () => void
  finish: string
  canAdvance?: boolean
  children: ReactNode
}) {
  return (
    <div data-block="shared/step-navigation" className="grid gap-5">
      <Milestones stages={steps} current={step} />
      {children}
      <div className="flex justify-between">
        <Button
          variant="outline"
          disabled={!step}
          onClick={() => onStep(step - 1)}
        >
          Back
        </Button>
        <Button
          disabled={!canAdvance}
          onClick={() =>
            step === steps.length - 1 ? onFinish() : onStep(step + 1)
          }
        >
          {step === steps.length - 1 ? finish : "Next"}
        </Button>
      </div>
    </div>
  )
}
