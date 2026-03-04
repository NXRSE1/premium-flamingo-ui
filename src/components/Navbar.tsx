"use client"
import { useState, useEffect } from "react"
import Link from "next/link"
import { motion, AnimatePresence } from "framer-motion"

const navItems = [
  {
    label: "Shop", href: "/shop",
    children: [
      { label: "Shop All", href: "/shop" },
      { label: "Most Loved", href: "/shop" },
      { label: "Candles", href: "/shop" },
      { label: "Bath & Body", href: "/shop" },
      { label: "Pantry", href: "/shop" },
      { label: "Gifts & Sets", href: "/shop" },
    ],
  },
  { label: "The Estate", href: "/about", children: [] },
  { label: "Journal", href: "/journal", children: [] },
]

export default function Navbar() {
  const [scrolled, setScrolled] = useState(false)
  const [mobileOpen, setMobileOpen] = useState(false)
  const [activeDropdown, setActiveDropdown] = useState<string | null>(null)

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 20)
    window.addEventListener("scroll", onScroll)
    return () => window.removeEventListener("scroll", onScroll)
  }, [])

  return (
    <div className="w-full">
      <div className="w-full bg-[#45523E] text-white text-center py-2 text-[11px] tracking-[0.12em] uppercase">
        Free shipping on orders over $150 &nbsp;·&nbsp; Subscribe &amp; Save 10%
      </div>
      <header className={`sticky top-0 z-50 w-full transition-all duration-300 ${scrolled ? "bg-[#FCFBF6]/95 backdrop-blur-sm shadow-sm" : "bg-[#FCFBF6]"}`}>
        <nav className="max-w-[1280px] mx-auto px-6 md:px-12 flex items-center h-16 md:h-20 relative">
          <div className="hidden md:flex items-center gap-8">
            {navItems.map((item) => (
              <div key={item.label} className="relative"
                onMouseEnter={() => item.children.length > 0 && setActiveDropdown(item.label)}
                onMouseLeave={() => setActiveDropdown(null)}>
                <Link href={item.href} className="text-[#45523E] text-sm tracking-wide hover:opacity-60 transition-opacity">{item.label}</Link>
                <AnimatePresence>
                  {activeDropdown === item.label && item.children.length > 0 && (
                    <motion.div initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: 8 }} transition={{ duration: 0.18 }}
                      className="absolute top-full left-0 mt-2 w-48 bg-[#FCFBF6] border border-[#D4C5A9] rounded-[10px] shadow-lg py-2 z-50">
                      {item.children.map((child) => (
                        <Link key={child.label} href={child.href} className="block px-4 py-2 text-sm text-[#45523E] hover:bg-[#F5F0E8] transition-colors">{child.label}</Link>
                      ))}
                    </motion.div>
                  )}
                </AnimatePresence>
              </div>
            ))}
          </div>
          <Link href="/" className="absolute left-1/2 -translate-x-1/2 font-serif text-xl md:text-2xl tracking-[0.08em] text-[#45523E] uppercase whitespace-nowrap">
            Flamingo Estate
          </Link>
          <div className="hidden md:flex items-center gap-6 ml-auto">
            <Link href="/about" className="text-sm text-[#45523E] tracking-wide hover:opacity-60 transition-opacity">About</Link>
            <Link href="/shop" className="text-sm text-[#45523E] tracking-wide hover:opacity-60 transition-opacity">Cart (0)</Link>
          </div>
          <button className="md:hidden ml-auto text-[#45523E] p-2 flex flex-col gap-1.5"
            onClick={() => setMobileOpen((v) => !v)} aria-label="Toggle menu">
            <span className="w-5 h-px bg-current block" />
            <span className="w-5 h-px bg-current block" />
            <span className="w-5 h-px bg-current block" />
          </button>
        </nav>
        <AnimatePresence>
          {mobileOpen && (
            <motion.div initial={{ height: 0, opacity: 0 }} animate={{ height: "auto", opacity: 1 }} exit={{ height: 0, opacity: 0 }}
              className="md:hidden bg-[#FCFBF6] border-t border-[#D4C5A9] overflow-hidden">
              <div className="px-6 py-4 flex flex-col gap-4">
                {navItems.map((item) => (
                  <Link key={item.label} href={item.href} className="text-[#45523E] text-sm tracking-wide"
                    onClick={() => setMobileOpen(false)}>{item.label}</Link>
                ))}
                <Link href="/about" className="text-[#45523E] text-sm tracking-wide" onClick={() => setMobileOpen(false)}>About</Link>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </header>
    </div>
  )
}
