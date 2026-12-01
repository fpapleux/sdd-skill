"use client"

import * as React from "react"

import { Button } from "@/components/ui/button"
import {
  Field,
  FieldDescription,
  FieldError,
  FieldGroup,
  FieldLabel,
} from "@/components/ui/field"
import { Spinner } from "@/components/ui/spinner"

import { notify } from "./feedback"

/** What a form action returns: a message, and an error per field name. */
export type FormState = {
  ok?: boolean
  message?: string
  errors?: Record<string, string>
}

/** A server action (`"use server"`) that receives the form's data. */
export type FormAction = (
  state: FormState,
  formData: FormData
) => Promise<FormState>

const FormContext = React.createContext<{
  errors: Record<string, string>
  pending: boolean
}>({ errors: {}, pending: false })

/**
 * The one way to build a form. It posts to a server action, shows each
 * field's error from the action's result, disables itself while pending and
 * reports the result's message as a toast.
 */
export function Form({
  action,
  submitLabel,
  secondaryAction,
  children,
}: {
  action: FormAction
  submitLabel: string
  secondaryAction?: React.ReactNode
  children: React.ReactNode
}) {
  const [state, formAction, pending] = React.useActionState(action, {})

  React.useEffect(() => {
    if (!state.message) return
    if (state.ok) notify.success(state.message)
    else notify.error(state.message)
  }, [state])

  return (
    <FormContext.Provider value={{ errors: state.errors ?? {}, pending }}>
      <form action={formAction} noValidate aria-busy={pending}>
        <FieldGroup>
          {children}
          <Field orientation="horizontal">
            <Button type="submit" disabled={pending}>
              {pending ? <Spinner data-icon="inline-start" /> : null}
              {submitLabel}
            </Button>
            {secondaryAction}
          </Field>
        </FieldGroup>
      </form>
    </FormContext.Provider>
  )
}

/**
 * One labeled field of a Form. Pass exactly one control (Input, Textarea,
 * Select, Checkbox, Switch, ...) as the child; FormField gives it its id,
 * name, disabled and invalid state.
 */
export function FormField({
  name,
  label,
  description,
  orientation = "vertical",
  children,
}: {
  name: string
  label: string
  description?: string
  orientation?: "vertical" | "horizontal"
  children: React.ReactElement<Record<string, unknown>>
}) {
  const { errors, pending } = React.useContext(FormContext)
  const id = `field-${name}`
  const error = errors[name]
  const control = React.cloneElement(children, {
    id,
    name,
    disabled: pending || undefined,
    "aria-invalid": error ? true : undefined,
    "aria-describedby": error ? `${id}-error` : undefined,
  })
  return (
    <Field data-invalid={error ? true : undefined} orientation={orientation}>
      <FieldLabel htmlFor={id}>{label}</FieldLabel>
      {control}
      {description ? <FieldDescription>{description}</FieldDescription> : null}
      <FieldError id={`${id}-error`}>{error}</FieldError>
    </Field>
  )
}
