import NextLink from "next/link"
import { Grid, Section } from "@/components/layout"
import { DetailPage } from "@/components/templates"
import {
  Card,
  CardHeader,
  CardTitle,
  CardDescription,
} from "@/components/ui/card"
import entries from "./navigation.json"

export default function AdminGallery() {
  const areas = [...new Set(entries.map((e) => e.area))]
  return (
    <DetailPage
      title="Admin compositions"
      breadcrumbs={[
        { title: "Gallery", href: "/gallery" },
        { title: "Admin compositions" },
      ]}
    >
      {areas.map((area) => (
        <Section key={area} title={area}>
          {[
            ...new Set(
              entries.filter((e) => e.area === area).map((e) => e.purpose)
            ),
          ].map((purpose) => (
            <Section key={purpose} title={purpose}>
              <Grid columns="cards">
                {entries
                  .filter((e) => e.area === area && e.purpose === purpose)
                  .map((e) => (
                    <Card key={e.gallery}>
                      <CardHeader>
                        <CardTitle>
                          <NextLink href={e.gallery}>{e.name}</NextLink>
                        </CardTitle>
                        <CardDescription>{e.bestFor}</CardDescription>
                      </CardHeader>
                    </Card>
                  ))}
              </Grid>
            </Section>
          ))}
        </Section>
      ))}
    </DetailPage>
  )
}
