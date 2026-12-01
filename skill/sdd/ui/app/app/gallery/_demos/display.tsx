"use client"

import * as React from "react"
import Image from "next/image"
import { InfoIcon, TriangleAlertIcon } from "lucide-react"
import { Bar, BarChart, CartesianGrid, XAxis } from "recharts"

import { Grid, Stack, Text } from "@/components/layout"
import { DataState } from "@/components/patterns"
import {
  Accordion,
  AccordionContent,
  AccordionItem,
  AccordionTrigger,
} from "@/components/ui/accordion"
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert"
import { AspectRatio } from "@/components/ui/aspect-ratio"
import {
  Avatar,
  AvatarFallback,
  AvatarGroup,
  AvatarGroupCount,
} from "@/components/ui/avatar"
import { Button } from "@/components/ui/button"
import {
  Card,
  CardAction,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"
import {
  Carousel,
  CarouselContent,
  CarouselItem,
  CarouselNext,
  CarouselPrevious,
} from "@/components/ui/carousel"
import {
  ChartContainer,
  ChartTooltip,
  ChartTooltipContent,
  type ChartConfig,
} from "@/components/ui/chart"
import {
  Collapsible,
  CollapsibleContent,
  CollapsibleTrigger,
} from "@/components/ui/collapsible"
import {
  Item,
  ItemActions,
  ItemContent,
  ItemDescription,
  ItemGroup,
  ItemTitle,
} from "@/components/ui/item"
import { Progress } from "@/components/ui/progress"
import {
  ResizableHandle,
  ResizablePanel,
  ResizablePanelGroup,
} from "@/components/ui/resizable"
import { ScrollArea } from "@/components/ui/scroll-area"
import { Separator } from "@/components/ui/separator"
import { Spinner } from "@/components/ui/spinner"
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"

import { Demo } from "./demo"

const chartData = [
  { month: "Jan", visits: 186 },
  { month: "Feb", visits: 305 },
  { month: "Mar", visits: 237 },
  { month: "Apr", visits: 273 },
  { month: "May", visits: 209 },
  { month: "Jun", visits: 214 },
]

const chartConfig = {
  visits: { label: "Visits", color: "var(--chart-2)" },
} satisfies ChartConfig

const releases = Array.from({ length: 12 }, (_, index) => `Release 1.${index}`)

export function DisplayDemos() {
  return (
    <>
      <Demo name="Card" use="A framed group of related content.">
        <Card size="sm">
          <CardHeader>
            <CardTitle>Starter plan</CardTitle>
            <CardDescription>For small teams.</CardDescription>
            <CardAction>
              <Button variant="outline" size="sm">
                Change
              </Button>
            </CardAction>
          </CardHeader>
          <CardContent>
            <Text>3 of 5 seats used.</Text>
          </CardContent>
          <CardFooter>
            <Text tone="muted" size="sm">
              Renews on 1 March.
            </Text>
          </CardFooter>
        </Card>
      </Demo>
      <Demo name="Alert" use="A message that stays on the page.">
        <Alert>
          <InfoIcon />
          <AlertTitle>Maintenance on Sunday</AlertTitle>
          <AlertDescription>
            The service is read-only from 2 to 3 AM.
          </AlertDescription>
        </Alert>
        <Alert variant="destructive">
          <TriangleAlertIcon />
          <AlertTitle>Payment failed</AlertTitle>
          <AlertDescription>Update the card on file.</AlertDescription>
        </Alert>
      </Demo>
      <Demo name="Table" use="Rows and columns. In pages, use DataTable.">
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>Invoice</TableHead>
              <TableHead>Status</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            <TableRow>
              <TableCell>INV-001</TableCell>
              <TableCell>Paid</TableCell>
            </TableRow>
            <TableRow>
              <TableCell>INV-002</TableCell>
              <TableCell>Pending</TableCell>
            </TableRow>
          </TableBody>
        </Table>
      </Demo>
      <Demo name="Tabs" use="Switch between views of the same thing.">
        <Tabs defaultValue="overview">
          <TabsList>
            <TabsTrigger value="overview">Overview</TabsTrigger>
            <TabsTrigger value="activity">Activity</TabsTrigger>
          </TabsList>
          <TabsContent value="overview">
            <Text>Everything at a glance.</Text>
          </TabsContent>
          <TabsContent value="activity">
            <Text>Recent changes.</Text>
          </TabsContent>
        </Tabs>
      </Demo>
      <Demo name="Accordion" use="Sections the reader opens one at a time.">
        <Accordion defaultValue={["shipping"]}>
          <AccordionItem value="shipping">
            <AccordionTrigger>How long is shipping?</AccordionTrigger>
            <AccordionContent>Three to five working days.</AccordionContent>
          </AccordionItem>
          <AccordionItem value="returns">
            <AccordionTrigger>Can I return an item?</AccordionTrigger>
            <AccordionContent>Yes, within 30 days.</AccordionContent>
          </AccordionItem>
        </Accordion>
      </Demo>
      <Demo name="Collapsible" use="Show or hide one block of detail.">
        <Collapsible>
          <CollapsibleTrigger render={<Button variant="outline" size="sm" />}>
            Show details
          </CollapsibleTrigger>
          <CollapsibleContent>
            <Text tone="muted">Created on 2 May by the billing team.</Text>
          </CollapsibleContent>
        </Collapsible>
      </Demo>
      <Demo name="Avatar" use="A person or team, with initials as fallback.">
        <Stack direction="row" gap="md" align="center">
          <Avatar>
            <AvatarFallback>AL</AvatarFallback>
          </Avatar>
          <AvatarGroup>
            <Avatar>
              <AvatarFallback>GH</AvatarFallback>
            </Avatar>
            <Avatar>
              <AvatarFallback>KJ</AvatarFallback>
            </Avatar>
            <AvatarGroupCount>+3</AvatarGroupCount>
          </AvatarGroup>
        </Stack>
      </Demo>
      <Demo name="Item" use="A row in a list: title, description, actions.">
        <ItemGroup>
          <Item variant="outline">
            <ItemContent>
              <ItemTitle>Two-factor authentication</ItemTitle>
              <ItemDescription>Ask for a code at sign-in.</ItemDescription>
            </ItemContent>
            <ItemActions>
              <Button variant="outline" size="sm">
                Set up
              </Button>
            </ItemActions>
          </Item>
        </ItemGroup>
      </Demo>
      <Demo name="Progress" use="How far a task has got.">
        <Progress value={60} />
      </Demo>
      <Demo name="Spinner" use="Work in progress, inline or in a button.">
        <Stack direction="row" gap="sm" align="center">
          <Spinner />
          <Button disabled>
            <Spinner data-icon="inline-start" />
            Saving
          </Button>
        </Stack>
      </Demo>
      <Demo
        name="Skeleton"
        use="A placeholder while content loads. Use DataState."
      >
        <DataState status="loading" empty={{ title: "Nothing" }} />
      </Demo>
      <Demo name="Separator" use="A line between groups.">
        <Text>Above</Text>
        <Separator />
        <Text>Below</Text>
      </Demo>
      <Demo name="Aspect ratio" use="Keeps media at a fixed shape.">
        <AspectRatio ratio={16 / 9}>
          <Image
            src="/placeholder.svg"
            alt="Placeholder landscape"
            fill
            unoptimized
          />
        </AspectRatio>
      </Demo>
      <Demo name="Scroll area" use="A box with its own scrollbar.">
        <ScrollArea>
          <Stack gap="sm">
            {releases.slice(0, 6).map((release) => (
              <Text key={release}>{release}</Text>
            ))}
          </Stack>
        </ScrollArea>
      </Demo>
      <Demo name="Resizable" use="Panels the user can resize.">
        <ResizablePanelGroup orientation="horizontal">
          <ResizablePanel defaultSize="50%">
            <Text>Files</Text>
          </ResizablePanel>
          <ResizableHandle withHandle />
          <ResizablePanel defaultSize="50%">
            <Text>Preview</Text>
          </ResizablePanel>
        </ResizablePanelGroup>
      </Demo>
      <Demo name="Carousel" use="A row of slides, one at a time.">
        <Grid columns="three">
          <Text tone="muted">Previous</Text>
          <Carousel>
            <CarouselContent>
              {[1, 2, 3].map((slide) => (
                <CarouselItem key={slide}>
                  <Card>
                    <CardHeader>
                      <CardTitle>Slide {slide}</CardTitle>
                    </CardHeader>
                  </Card>
                </CarouselItem>
              ))}
            </CarouselContent>
            <CarouselPrevious />
            <CarouselNext />
          </Carousel>
          <Text tone="muted">Next</Text>
        </Grid>
      </Demo>
      <Demo name="Chart" use="Numbers over time or by category (Recharts).">
        <ChartContainer config={chartConfig}>
          <BarChart accessibilityLayer data={chartData}>
            <CartesianGrid vertical={false} />
            <XAxis dataKey="month" tickLine={false} axisLine={false} />
            <ChartTooltip content={<ChartTooltipContent />} />
            <Bar dataKey="visits" fill="var(--color-visits)" radius={4} />
          </BarChart>
        </ChartContainer>
      </Demo>
    </>
  )
}
