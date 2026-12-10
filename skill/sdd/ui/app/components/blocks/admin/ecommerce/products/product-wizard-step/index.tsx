import type { ReactNode } from "react"
import { Button } from "@/components/ui/button"
export function ProductWizardStep({
  steps,
  step,
  onStep,
  onFinish,
  children,
}: {
  steps: string[]
  step: number
  onStep: (i: number) => void
  onFinish: () => void
  children: ReactNode
}) {
  return (
    <section
      data-block="ecommerce/products/product-wizard-step"
      className="grid gap-5"
    >
      <ol aria-label="Setup progress" className="flex flex-wrap gap-3">
        {steps.map((s, i) => (
          <li
            key={s}
            aria-current={i === step ? "step" : undefined}
            className={i === step ? "font-bold" : "text-muted-foreground"}
          >
            {i + 1}. {s}
          </li>
        ))}
      </ol>
      <h2 className="text-xl font-semibold">{steps[step]}</h2>
      {children}
      <div className="flex justify-between gap-2">
        <Button
          type="button"
          variant="outline"
          disabled={!step}
          onClick={() => onStep(step - 1)}
        >
          Back
        </Button>
        <Button
          type="button"
          onClick={() =>
            step === steps.length - 1 ? onFinish() : onStep(step + 1)
          }
        >
          {step === steps.length - 1 ? "Save product" : "Next"}
        </Button>
      </div>
    </section>
  )
}
