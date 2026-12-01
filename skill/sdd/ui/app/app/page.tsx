import NextLink from "next/link"

import { LandingPage } from "@/components/templates"
import { Button } from "@/components/ui/button"

export default function HomePage() {
  return (
    <LandingPage
      title="Your app starts here"
      description="Every screen is built from the approved components, the layout layer and one template per page."
      actions={
        <Button render={<NextLink href="/gallery" />} nativeButton={false}>
          Open the gallery
        </Button>
      }
      features={[
        {
          title: "Components",
          description: "All shadcn components, styled by the project theme.",
        },
        {
          title: "Layout layer",
          description: "Page, Section, Stack, Grid, Heading and Text.",
        },
        {
          title: "Templates",
          description:
            "List, detail, form, dashboard, settings, sign-in, landing.",
        },
      ]}
    />
  )
}
