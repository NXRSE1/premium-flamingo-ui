"use client"
import Link from "next/link"

const footerColumns = [
  {
    heading: "Shop",
    links: [
      { label: "Shop All", href: "/shop" },
      { label: "Most Loved", href: "/shop" },
      { label: "Subscription", href: "/shop" },
      { label: "Get $20", href: "/shop" },
    ],
  },
  {
    heading: "Category",
    links: [
      { label: "Pantry", href: "/shop" },
      { label: "Candles", href: "/shop" },
      { label: "Bath & Body", href: "/shop" },
      { label: "Gifts & Sets", href: "/shop" },
      { label: "Produce & Flowers", href: "/shop" },
    ],
  },
  {
    heading: "The Estate",
    links: [
      { label: "About Us", href: "/about" },
      { label: "The Flamingo Fund", href: "/about" },
      { label: "Journal", href: "/journal" },
      { label: "Recipes", href: "/journal" },
      { label: "Careers", href: "/about" },
    ],
  },
  {
    heading: "Help",
    links: [
      { label: "Order Tracking", href: "/" },
      { label: "Returns & Exchanges", href: "/" },
      { label: "Shipping Policy", href: "/" },
      { label: "Contact Us", href: "/" },
      { label: "FAQs", href: "/" },
    ],
  },
]

const socialLinks = [
  { label: "Instagram", href: "https://www.instagram.com/flamingo_estate/" },
  { label: "Facebook", href: "https://www.facebook.com/flamingoestate/" },
  { label: "Pinterest", href: "https://www.pinterest.com/flamingoestate" },
  { label: "Spotify", href: "https://open.spotify.com/user/dwl552u5llksm5sjnx4ty02l7" },
]

export default function Footer() {
  return (
    <footer className="w-full bg-[#FCFBF6] border-t border-[#D4C5A9] pt-16 pb-10 px-6 md:px-12">
      <div className="max-w-[1280px] mx-auto">
        <div className="grid grid-cols-2 md:grid-cols-4 gap-8 md:gap-12 mb-14">
          {footerColumns.map((col) => (
            <div key={col.heading}>
              <p className="text-[11px] tracking-[0.14em] uppercase text-[#45523E] font-medium mb-5">{col.heading}</p>
              <ul className="flex flex-col gap-3">
                {col.links.map((link) => (
                  <li key={link.label}>
                    <Link href={link.href} className="text-sm text-[#45523E]/70 hover:text-[#45523E] transition-colors">{link.label}</Link>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
        <div className="border-t border-[#D4C5A9] pt-8 flex flex-col md:flex-row items-center justify-between gap-4">
          <Link href="/" className="font-serif text-xl tracking-[0.08em] text-[#45523E] uppercase">Flamingo Estate</Link>
          <div className="flex items-center gap-6">
            {socialLinks.map((s) => (
              <a key={s.label} href={s.href} target="_blank" rel="noopener noreferrer"
                className="text-xs text-[#45523E]/60 hover:text-[#45523E] transition-colors tracking-wide">{s.label}</a>
            ))}
          </div>
          <p className="text-xs text-[#45523E]/50">© 2026 Flamingo Estate. All Rights Reserved.</p>
        </div>
        <div className="mt-4 flex items-center justify-center gap-4">
          <Link href="/" className="text-xs text-[#45523E]/50 hover:text-[#45523E] transition-colors">Privacy</Link>
          <span className="text-[#D4C5A9]">·</span>
          <Link href="/" className="text-xs text-[#45523E]/50 hover:text-[#45523E] transition-colors">Terms of Service</Link>
          <span className="text-[#D4C5A9]">·</span>
          <Link href="/" className="text-xs text-[#45523E]/50 hover:text-[#45523E] transition-colors">Accessibility</Link>
        </div>
      </div>
    </footer>
  )
}
