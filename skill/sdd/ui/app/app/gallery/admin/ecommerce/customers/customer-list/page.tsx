import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/customers/customer-list/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
import Link from "next/link"
import { Button } from "@/components/ui/button"
export default function Page() {
  return (
    <ListPage
      title="Customer accounts"
      actions={
        <Button
          nativeButton={false}
          render={
            <Link href="/gallery/admin/ecommerce/customers/customer-editor" />
          }
        >
          Edit account
        </Button>
      }
    >
      <GalleryStates subject="customers">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
