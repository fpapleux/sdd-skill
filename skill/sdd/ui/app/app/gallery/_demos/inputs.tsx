"use client"

import * as React from "react"
import { SearchIcon } from "lucide-react"

import { Stack, Text } from "@/components/layout"
import { Calendar } from "@/components/ui/calendar"
import { Checkbox } from "@/components/ui/checkbox"
import {
  Combobox,
  ComboboxContent,
  ComboboxEmpty,
  ComboboxInput,
  ComboboxItem,
  ComboboxList,
} from "@/components/ui/combobox"
import {
  Field,
  FieldDescription,
  FieldGroup,
  FieldLabel,
  FieldLegend,
  FieldSet,
} from "@/components/ui/field"
import { Input } from "@/components/ui/input"
import {
  InputGroup,
  InputGroupAddon,
  InputGroupInput,
} from "@/components/ui/input-group"
import {
  InputOTP,
  InputOTPGroup,
  InputOTPSeparator,
  InputOTPSlot,
} from "@/components/ui/input-otp"
import { Label } from "@/components/ui/label"
import { NativeSelect, NativeSelectOption } from "@/components/ui/native-select"
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group"
import {
  Select,
  SelectContent,
  SelectGroup,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select"
import { Slider } from "@/components/ui/slider"
import { Switch } from "@/components/ui/switch"
import { Textarea } from "@/components/ui/textarea"

import { Demo } from "./demo"

const fruits = [
  { label: "Apple", value: "apple" },
  { label: "Banana", value: "banana" },
  { label: "Cherry", value: "cherry" },
]

const cities = ["Amsterdam", "Berlin", "Lisbon", "Madrid", "Paris", "Rome"]

export function InputDemos() {
  const [date, setDate] = React.useState<Date | undefined>(undefined)
  return (
    <>
      <Demo
        name="Field"
        use="Label, control, help and error, laid out together."
      >
        <FieldGroup>
          <Field>
            <FieldLabel htmlFor="demo-name">Name</FieldLabel>
            <Input id="demo-name" placeholder="Ada Lovelace" />
            <FieldDescription>As it appears on invoices.</FieldDescription>
          </Field>
        </FieldGroup>
      </Demo>
      <Demo name="Input" use="One line of text.">
        <Input placeholder="Email address" type="email" />
      </Demo>
      <Demo
        name="Input group"
        use="An input with an icon, text or button attached."
      >
        <InputGroup>
          <InputGroupInput placeholder="Search" />
          <InputGroupAddon>
            <SearchIcon />
          </InputGroupAddon>
        </InputGroup>
      </Demo>
      <Demo name="Textarea" use="Several lines of text.">
        <Textarea placeholder="Write a note" />
      </Demo>
      <Demo name="Label" use="Names a control. Inside forms, FieldLabel.">
        <Stack direction="row" gap="sm" align="center">
          <Checkbox id="demo-terms" />
          <Label htmlFor="demo-terms">Accept the terms</Label>
        </Stack>
      </Demo>
      <Demo name="Checkbox" use="Turns one option on or off in a form.">
        <FieldSet>
          <FieldLegend variant="label">Notify me about</FieldLegend>
          <Field orientation="horizontal">
            <Checkbox id="demo-c1" defaultChecked />
            <FieldLabel htmlFor="demo-c1">Comments</FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <Checkbox id="demo-c2" />
            <FieldLabel htmlFor="demo-c2">Mentions</FieldLabel>
          </Field>
        </FieldSet>
      </Demo>
      <Demo name="Radio group" use="One choice of a few, all visible.">
        <RadioGroup defaultValue="monthly">
          <Field orientation="horizontal">
            <RadioGroupItem value="monthly" id="demo-r1" />
            <FieldLabel htmlFor="demo-r1">Monthly</FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <RadioGroupItem value="yearly" id="demo-r2" />
            <FieldLabel htmlFor="demo-r2">Yearly</FieldLabel>
          </Field>
        </RadioGroup>
      </Demo>
      <Demo name="Switch" use="A setting that applies at once.">
        <Field orientation="horizontal">
          <Switch id="demo-switch" defaultChecked />
          <FieldLabel htmlFor="demo-switch">Email digests</FieldLabel>
        </Field>
      </Demo>
      <Demo name="Select" use="One choice from a list of more than a few.">
        <Select items={fruits} defaultValue="apple">
          <SelectTrigger>
            <SelectValue />
          </SelectTrigger>
          <SelectContent>
            <SelectGroup>
              {fruits.map((item) => (
                <SelectItem key={item.value} value={item.value}>
                  {item.label}
                </SelectItem>
              ))}
            </SelectGroup>
          </SelectContent>
        </Select>
      </Demo>
      <Demo name="Native select" use="A plain browser select, best on mobile.">
        <NativeSelect defaultValue="eur">
          <NativeSelectOption value="eur">Euro</NativeSelectOption>
          <NativeSelectOption value="usd">US dollar</NativeSelectOption>
        </NativeSelect>
      </Demo>
      <Demo name="Combobox" use="Pick from a long list by typing.">
        <Combobox items={cities}>
          <ComboboxInput placeholder="Choose a city" />
          <ComboboxContent>
            <ComboboxEmpty>No city found.</ComboboxEmpty>
            <ComboboxList>
              {(item: string) => (
                <ComboboxItem key={item} value={item}>
                  {item}
                </ComboboxItem>
              )}
            </ComboboxList>
          </ComboboxContent>
        </Combobox>
      </Demo>
      <Demo name="Slider" use="A value in a range.">
        <Slider defaultValue={[40]} max={100} step={1} />
      </Demo>
      <Demo name="Input OTP" use="A one-time code.">
        <InputOTP maxLength={6}>
          <InputOTPGroup>
            <InputOTPSlot index={0} />
            <InputOTPSlot index={1} />
            <InputOTPSlot index={2} />
          </InputOTPGroup>
          <InputOTPSeparator />
          <InputOTPGroup>
            <InputOTPSlot index={3} />
            <InputOTPSlot index={4} />
            <InputOTPSlot index={5} />
          </InputOTPGroup>
        </InputOTP>
      </Demo>
      <Demo name="Calendar" use="Pick a date or a range.">
        <Calendar mode="single" selected={date} onSelect={setDate} />
        <Text tone="muted" size="sm">
          {date ? date.toDateString() : "No date picked."}
        </Text>
      </Demo>
    </>
  )
}
