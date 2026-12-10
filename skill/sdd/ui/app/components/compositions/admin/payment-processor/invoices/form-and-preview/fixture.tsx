"use client"
import { Composition } from "./index"
import { useInvoiceDraft } from "../../invoice-draft-fixture"
export default function Fixture() {
  const draft = useInvoiceDraft()
  return <Composition {...draft} />
}
