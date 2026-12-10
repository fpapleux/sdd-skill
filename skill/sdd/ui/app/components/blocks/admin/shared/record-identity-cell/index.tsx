import Image from "next/image"
import Link from "next/link"
export function RecordIdentityCell({
  name,
  href,
  image,
}: {
  name: string
  href: string
  image: string
}) {
  return (
    <Link
      data-block="shared/record-identity-cell"
      href={href}
      className="inline-flex items-center gap-3 font-medium hover:underline"
    >
      <Image
        src={image}
        alt=""
        width={40}
        height={40}
        className="size-10 rounded-md object-cover"
      />
      {name}
    </Link>
  )
}
