import NextLink from "next/link"

import { Grid, Section } from "@/components/layout"
import { DetailPage } from "@/components/templates"
import { Button } from "@/components/ui/button"

import { ActionDemos } from "./_demos/actions"
import { ChatDemos } from "./_demos/chat"
import { DisplayDemos } from "./_demos/display"
import { InputDemos } from "./_demos/inputs"
import { FeedbackDemos, NavigationDemos, OverlayDemos } from "./_demos/overlays"
import { LayoutDemos, PatternDemos } from "./_demos/patterns"

const templates = [
  { title: "Admin compositions", href: "/gallery/admin" },
  { title: "List", href: "/gallery/templates/list" },
  { title: "Detail", href: "/gallery/templates/detail" },
  { title: "Form", href: "/gallery/templates/form" },
  { title: "Dashboard", href: "/gallery/templates/dashboard" },
  { title: "Settings", href: "/gallery/templates/settings" },
  { title: "Sign in", href: "/gallery/templates/auth" },
  { title: "Landing", href: "/" },
]

export const metadata = { title: "Gallery" }

export default function GalleryPage() {
  return (
    <DetailPage
      title="Gallery"
      description="Every component, layout piece and template in this project's theme. Review it before approving the design."
      breadcrumbs={[{ title: "Home", href: "/" }, { title: "Gallery" }]}
    >
      <Section
        title="Templates"
        description="One per page. Open each to review it."
      >
        <Grid columns="four" gap="sm">
          {templates.map((template) => (
            <Button
              key={template.href}
              variant="outline"
              render={<NextLink href={template.href} />}
              nativeButton={false}
            >
              {template.title}
            </Button>
          ))}
        </Grid>
      </Section>
      <Section
        title="Layout layer"
        description="The only source of layout, spacing and type."
      >
        <Grid columns="two">
          <LayoutDemos />
        </Grid>
      </Section>
      <Section
        title="Patterns"
        description="The one way each to build a form, confirm, give feedback and show data."
      >
        <Grid columns="two">
          <PatternDemos />
        </Grid>
      </Section>
      <Section title="Actions">
        <Grid columns="two">
          <ActionDemos />
        </Grid>
      </Section>
      <Section title="Forms and inputs">
        <Grid columns="two">
          <InputDemos />
        </Grid>
      </Section>
      <Section title="Data display">
        <Grid columns="two">
          <DisplayDemos />
        </Grid>
      </Section>
      <Section title="Overlays and menus">
        <Grid columns="two">
          <OverlayDemos />
        </Grid>
      </Section>
      <Section title="Navigation">
        <Grid columns="two">
          <NavigationDemos />
        </Grid>
      </Section>
      <Section title="Feedback">
        <Grid columns="two">
          <FeedbackDemos />
        </Grid>
      </Section>
      <Section title="Conversation">
        <Grid columns="two">
          <ChatDemos />
        </Grid>
      </Section>
    </DetailPage>
  )
}
