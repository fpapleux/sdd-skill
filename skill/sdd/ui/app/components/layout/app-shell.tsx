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
  icon?: React.ReactNode
}

/**
 * The application frame: a collapsible side navigation and a top bar around
 * the page. Use it once, in a route group's layout.tsx, for signed-in areas.
 * Marketing and sign-in pages don't use it.
 */
export function AppShell({
  brand,
  nav,
  footer,
  children,
}: {
  brand: string
  nav: NavItem[]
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
              <SidebarMenuButton size="lg" render={<NextLink href="/" />}>
                <span className="truncate font-heading font-semibold">
                  {brand}
                </span>
              </SidebarMenuButton>
            </SidebarMenuItem>
          </SidebarMenu>
        </SidebarHeader>
        <SidebarContent>
          <SidebarGroup>
            <SidebarGroupContent>
              <SidebarMenu>
                {nav.map((item) => (
                  <SidebarMenuItem key={item.href}>
                    <SidebarMenuButton
                      isActive={pathname === item.href}
                      tooltip={item.title}
                      render={<NextLink href={item.href} />}
                    >
                      {item.icon}
                      <span>{item.title}</span>
                    </SidebarMenuButton>
                  </SidebarMenuItem>
                ))}
              </SidebarMenu>
            </SidebarGroupContent>
          </SidebarGroup>
        </SidebarContent>
        {footer ? <SidebarFooter>{footer}</SidebarFooter> : null}
        <SidebarRail />
      </Sidebar>
      <div
        data-slot="app-shell-content"
        className="relative flex w-full min-w-0 flex-1 flex-col bg-background"
      >
        <header className="flex h-12 shrink-0 items-center gap-(--gap-sm) border-b px-(--page-gutter)">
          <SidebarTrigger />
        </header>
        {children}
      </div>
    </SidebarProvider>
  )
}
