import { GalleryFrame } from "@/components/compositions/admin/gallery-frame"
import entries from "./navigation.json"
export default function Layout({ children }: { children: React.ReactNode }) {
  return <GalleryFrame entries={entries}>{children}</GalleryFrame>
}
