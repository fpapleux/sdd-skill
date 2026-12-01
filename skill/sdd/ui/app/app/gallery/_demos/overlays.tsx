"use client"

import * as React from "react"
import NextLink from "next/link"
import {
  CalendarIcon,
  CreditCardIcon,
  SettingsIcon,
  UserIcon,
} from "lucide-react"

import { Stack, Text } from "@/components/layout"
import { notify } from "@/components/patterns"
import {
  AlertDialog,
  AlertDialogAction,
  AlertDialogCancel,
  AlertDialogContent,
  AlertDialogDescription,
  AlertDialogFooter,
  AlertDialogHeader,
  AlertDialogTitle,
  AlertDialogTrigger,
} from "@/components/ui/alert-dialog"
import {
  Breadcrumb,
  BreadcrumbItem,
  BreadcrumbLink,
  BreadcrumbList,
  BreadcrumbPage,
  BreadcrumbSeparator,
} from "@/components/ui/breadcrumb"
import { Button } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import {
  Command,
  CommandEmpty,
  CommandGroup,
  CommandInput,
  CommandItem,
  CommandList,
  CommandSeparator,
  CommandShortcut,
} from "@/components/ui/command"
import {
  ContextMenu,
  ContextMenuContent,
  ContextMenuGroup,
  ContextMenuItem,
  ContextMenuTrigger,
} from "@/components/ui/context-menu"
import {
  Dialog,
  DialogClose,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog"
import { DirectionProvider } from "@/components/ui/direction"
import {
  Drawer,
  DrawerClose,
  DrawerContent,
  DrawerDescription,
  DrawerFooter,
  DrawerHeader,
  DrawerTitle,
  DrawerTrigger,
} from "@/components/ui/drawer"
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuGroup,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu"
import {
  HoverCard,
  HoverCardContent,
  HoverCardTrigger,
} from "@/components/ui/hover-card"
import {
  Menubar,
  MenubarContent,
  MenubarGroup,
  MenubarItem,
  MenubarMenu,
  MenubarShortcut,
  MenubarTrigger,
} from "@/components/ui/menubar"
import {
  NavigationMenu,
  NavigationMenuContent,
  NavigationMenuItem,
  NavigationMenuLink,
  NavigationMenuList,
  NavigationMenuTrigger,
} from "@/components/ui/navigation-menu"
import {
  Pagination,
  PaginationContent,
  PaginationEllipsis,
  PaginationItem,
  PaginationLink,
  PaginationNext,
  PaginationPrevious,
} from "@/components/ui/pagination"
import {
  Popover,
  PopoverContent,
  PopoverDescription,
  PopoverHeader,
  PopoverTitle,
  PopoverTrigger,
} from "@/components/ui/popover"
import {
  Sheet,
  SheetContent,
  SheetDescription,
  SheetHeader,
  SheetTitle,
  SheetTrigger,
} from "@/components/ui/sheet"
import {
  Toaster as BaseToaster,
  toast as baseToast,
} from "@/components/ui/toast"
import {
  Tooltip,
  TooltipContent,
  TooltipTrigger,
} from "@/components/ui/tooltip"

import { Demo } from "./demo"

export function OverlayDemos() {
  return (
    <>
      <Demo name="Dialog" use="A focused task on top of the page.">
        <Dialog>
          <DialogTrigger render={<Button variant="outline" />}>
            Rename
          </DialogTrigger>
          <DialogContent>
            <DialogHeader>
              <DialogTitle>Rename project</DialogTitle>
              <DialogDescription>Choose a short, clear name.</DialogDescription>
            </DialogHeader>
            <DialogFooter>
              <DialogClose render={<Button variant="outline" />}>
                Cancel
              </DialogClose>
              <DialogClose render={<Button />}>Save</DialogClose>
            </DialogFooter>
          </DialogContent>
        </Dialog>
      </Demo>
      <Demo
        name="Alert dialog"
        use="A blocking question. In pages, use ConfirmDialog."
      >
        <AlertDialog>
          <AlertDialogTrigger render={<Button variant="outline" />}>
            Sign out
          </AlertDialogTrigger>
          <AlertDialogContent>
            <AlertDialogHeader>
              <AlertDialogTitle>Sign out?</AlertDialogTitle>
              <AlertDialogDescription>
                You will need to sign in again.
              </AlertDialogDescription>
            </AlertDialogHeader>
            <AlertDialogFooter>
              <AlertDialogCancel>Cancel</AlertDialogCancel>
              <AlertDialogAction>Sign out</AlertDialogAction>
            </AlertDialogFooter>
          </AlertDialogContent>
        </AlertDialog>
      </Demo>
      <Demo name="Sheet" use="A side panel for secondary tasks or filters.">
        <Sheet>
          <SheetTrigger render={<Button variant="outline" />}>
            Filters
          </SheetTrigger>
          <SheetContent>
            <SheetHeader>
              <SheetTitle>Filters</SheetTitle>
              <SheetDescription>Narrow the list.</SheetDescription>
            </SheetHeader>
          </SheetContent>
        </Sheet>
      </Demo>
      <Demo name="Drawer" use="A panel that slides in, mostly on mobile.">
        <Drawer>
          <DrawerTrigger render={<Button variant="outline" />}>
            Open
          </DrawerTrigger>
          <DrawerContent>
            <DrawerHeader>
              <DrawerTitle>Delivery time</DrawerTitle>
              <DrawerDescription>
                We deliver within two hours.
              </DrawerDescription>
            </DrawerHeader>
            <DrawerFooter>
              <DrawerClose render={<Button />}>Done</DrawerClose>
            </DrawerFooter>
          </DrawerContent>
        </Drawer>
      </Demo>
      <Demo name="Popover" use="Extra controls next to their trigger.">
        <Popover>
          <PopoverTrigger render={<Button variant="outline" />}>
            Share
          </PopoverTrigger>
          <PopoverContent>
            <PopoverHeader>
              <PopoverTitle>Share link</PopoverTitle>
              <PopoverDescription>
                Anyone with the link can view.
              </PopoverDescription>
            </PopoverHeader>
          </PopoverContent>
        </Popover>
      </Demo>
      <Demo name="Hover card" use="A preview of a linked thing on hover.">
        <HoverCard>
          <HoverCardTrigger render={<Button variant="link" />}>
            Ada Lovelace
          </HoverCardTrigger>
          <HoverCardContent>
            <Text size="sm">Mathematician, wrote the first program.</Text>
          </HoverCardContent>
        </HoverCard>
      </Demo>
      <Demo name="Tooltip" use="A short label for an icon button.">
        <Tooltip>
          <TooltipTrigger
            render={
              <Button variant="outline" size="icon" aria-label="Settings" />
            }
          >
            <SettingsIcon />
          </TooltipTrigger>
          <TooltipContent>Settings</TooltipContent>
        </Tooltip>
      </Demo>
      <Demo name="Dropdown menu" use="Actions behind a button.">
        <DropdownMenu>
          <DropdownMenuTrigger render={<Button variant="outline" />}>
            Account
          </DropdownMenuTrigger>
          <DropdownMenuContent>
            <DropdownMenuGroup>
              <DropdownMenuLabel>My account</DropdownMenuLabel>
              <DropdownMenuItem>
                <UserIcon />
                Profile
              </DropdownMenuItem>
              <DropdownMenuItem>
                <CreditCardIcon />
                Billing
              </DropdownMenuItem>
            </DropdownMenuGroup>
            <DropdownMenuSeparator />
            <DropdownMenuGroup>
              <DropdownMenuItem variant="destructive">
                Sign out
              </DropdownMenuItem>
            </DropdownMenuGroup>
          </DropdownMenuContent>
        </DropdownMenu>
      </Demo>
      <Demo name="Context menu" use="Actions on right-click or long press.">
        <ContextMenu>
          <ContextMenuTrigger render={<Card size="sm" />}>
            <CardContent>
              <Text tone="muted">Right-click here</Text>
            </CardContent>
          </ContextMenuTrigger>
          <ContextMenuContent>
            <ContextMenuGroup>
              <ContextMenuItem>Copy</ContextMenuItem>
              <ContextMenuItem>Paste</ContextMenuItem>
            </ContextMenuGroup>
          </ContextMenuContent>
        </ContextMenu>
      </Demo>
      <Demo name="Menubar" use="Application menus, as in a desktop editor.">
        <Menubar>
          <MenubarMenu>
            <MenubarTrigger>File</MenubarTrigger>
            <MenubarContent>
              <MenubarGroup>
                <MenubarItem>
                  New file <MenubarShortcut>Ctrl N</MenubarShortcut>
                </MenubarItem>
                <MenubarItem>Open</MenubarItem>
              </MenubarGroup>
            </MenubarContent>
          </MenubarMenu>
          <MenubarMenu>
            <MenubarTrigger>Edit</MenubarTrigger>
            <MenubarContent>
              <MenubarGroup>
                <MenubarItem>Undo</MenubarItem>
                <MenubarItem>Redo</MenubarItem>
              </MenubarGroup>
            </MenubarContent>
          </MenubarMenu>
        </Menubar>
      </Demo>
      <Demo
        name="Command"
        use="Search and run commands; a palette in a dialog."
      >
        <Command>
          <CommandInput placeholder="Type a command" />
          <CommandList>
            <CommandEmpty>No results.</CommandEmpty>
            <CommandGroup heading="Suggestions">
              <CommandItem>
                <CalendarIcon />
                Calendar
              </CommandItem>
              <CommandItem>
                <UserIcon />
                Profile
                <CommandShortcut>Ctrl P</CommandShortcut>
              </CommandItem>
            </CommandGroup>
            <CommandSeparator />
          </CommandList>
        </Command>
      </Demo>
    </>
  )
}

export function NavigationDemos() {
  return (
    <>
      <Demo name="Breadcrumb" use="Where the page sits. Templates render it.">
        <Breadcrumb>
          <BreadcrumbList>
            <BreadcrumbItem>
              <BreadcrumbLink render={<NextLink href="/" />}>
                Home
              </BreadcrumbLink>
            </BreadcrumbItem>
            <BreadcrumbSeparator />
            <BreadcrumbItem>
              <BreadcrumbPage>Gallery</BreadcrumbPage>
            </BreadcrumbItem>
          </BreadcrumbList>
        </Breadcrumb>
      </Demo>
      <Demo name="Pagination" use="Move through pages of a long list.">
        <Pagination>
          <PaginationContent>
            <PaginationItem>
              <PaginationPrevious href="#" />
            </PaginationItem>
            <PaginationItem>
              <PaginationLink href="#" isActive>
                1
              </PaginationLink>
            </PaginationItem>
            <PaginationItem>
              <PaginationLink href="#">2</PaginationLink>
            </PaginationItem>
            <PaginationItem>
              <PaginationEllipsis />
            </PaginationItem>
            <PaginationItem>
              <PaginationNext href="#" />
            </PaginationItem>
          </PaginationContent>
        </Pagination>
      </Demo>
      <Demo name="Navigation menu" use="Top navigation of a public site.">
        <NavigationMenu>
          <NavigationMenuList>
            <NavigationMenuItem>
              <NavigationMenuTrigger>Products</NavigationMenuTrigger>
              <NavigationMenuContent>
                <Stack gap="sm">
                  <NavigationMenuLink render={<NextLink href="/gallery" />}>
                    Analytics
                  </NavigationMenuLink>
                  <NavigationMenuLink render={<NextLink href="/gallery" />}>
                    Automation
                  </NavigationMenuLink>
                </Stack>
              </NavigationMenuContent>
            </NavigationMenuItem>
            <NavigationMenuItem>
              <NavigationMenuLink render={<NextLink href="/gallery" />}>
                Pricing
              </NavigationMenuLink>
            </NavigationMenuItem>
          </NavigationMenuList>
        </NavigationMenu>
      </Demo>
      <Demo name="Sidebar" use="App navigation. Use it through AppShell.">
        <Text tone="muted">
          Shown around the dashboard template: open Templates, then Dashboard.
        </Text>
      </Demo>
      <Demo name="Direction" use="Right-to-left layout for a subtree.">
        <DirectionProvider direction="rtl">
          <Text>Text in a right-to-left region.</Text>
        </DirectionProvider>
      </Demo>
    </>
  )
}

export function FeedbackDemos() {
  return (
    <>
      <Demo
        name="Sonner (notify)"
        use="The one feedback after an action: a toast."
      >
        <Stack direction="row" gap="sm">
          <Button
            variant="outline"
            onClick={() => notify.success("Changes saved.")}
          >
            Success
          </Button>
          <Button
            variant="outline"
            onClick={() =>
              notify.error("Could not save.", "Check your connection.")
            }
          >
            Error
          </Button>
        </Stack>
      </Demo>
      <Demo name="Toast" use="Base UI toast. Not used in pages: use notify.">
        <BaseToaster>
          <Button
            variant="outline"
            onClick={() =>
              baseToast.add({
                title: "Event created",
                description: "Sunday at 9:00",
              })
            }
          >
            Show Base UI toast
          </Button>
        </BaseToaster>
      </Demo>
    </>
  )
}
