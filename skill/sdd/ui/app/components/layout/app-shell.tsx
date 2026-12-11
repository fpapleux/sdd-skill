"use client"

import * as React from "react"
import NextLink from "next/link"
import { usePathname } from "next/navigation"

import {
  Sidebar,
  SidebarContent,
  SidebarFooter,
  SidebarGroup,
  SidebarGroupContent,
  SidebarGroupLabel,
  SidebarHeader,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarProvider,
  SidebarRail,
  SidebarTrigger,
} from "@/components/ui/sidebar"

export type NavItem = {
  title: string
  href: string
  group?: string
  icon?: React.ReactNode
}

/**
 * The application frame: a collapsible side navigation and a top bar around
 * the page. Use it once, in a route group's layout.tsx, for signed-in areas.
 * Marketing and sign-in pages don't use it.
 */
export function AppShell({
  brand,
  brandHref = "/",
  nav,
  footer,
  utilities,
  children,
}: {
  brandHref?: string
  brand: string
  nav: NavItem[]
  utilities?: React.ReactNode
  footer?: React.ReactNode
  children: React.ReactNode
}) {
  const pathname = usePathname()
  return (
    <SidebarProvider>
      <Sidebar collapsible="icon">
        <SidebarHeader>
          <SidebarMenu>
            <SidebarMenuItem>
              <SidebarMenuButton
                size="lg"
                render={<NextLink href={brandHref} />}
              >
                <span className="truncate font-heading font-semibold">
                  {brand}
                </span>
              </SidebarMenuButton>
            </SidebarMenuItem>
          </SidebarMenu>
        </SidebarHeader>
        <SidebarContent>
          {[...new Set(nav.map((item) => item.group))].map((group) => (
            <SidebarGroup key={group ?? "navigation"}>
              {group && <SidebarGroupLabel>{group}</SidebarGroupLabel>}
              <SidebarGroupContent>
                <SidebarMenu>
                  {nav
                    .filter((item) => item.group === group)
                    .map((item) => (
                      <SidebarMenuItem key={item.href}>
                        <SidebarMenuButton
                          isActive={pathname === item.href}
                          tooltip={item.title}
                          render={
                            <NextLink
                              href={item.href}
                              aria-current={
                                pathname === item.href ? "page" : undefined
                              }
                            />
                          }
                        >
                          {item.icon}
                          <span>{item.title}</span>
                        </SidebarMenuButton>
                      </SidebarMenuItem>
                    ))}
                </SidebarMenu>
              </SidebarGroupContent>
            </SidebarGroup>
          ))}
        </SidebarContent>
        {footer ? <SidebarFooter>{footer}</SidebarFooter> : null}
        <SidebarRail />
      </Sidebar>
      <div
        data-slot="app-shell-content"
        className="relative flex w-full min-w-0 flex-1 flex-col bg-background"
      >
        <header className="flex h-12 shrink-0 items-center gap-(--gap-sm) border-b-(length:--border-width) px-(--page-gutter)">
          <SidebarTrigger />
          {utilities && (
            <div className="ml-auto flex items-center gap-2">{utilities}</div>
          )}
        </header>
        {children}
      </div>
    </SidebarProvider>
  )
}
