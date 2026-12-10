import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/original/users-and-tasks/user-directory-table/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="User directory table"
      description="Find members by identity, role and membership status."
    >
      <GalleryStates subject="user directory table">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
