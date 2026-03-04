#!/usr/bin/env python3
"""
Build script: writes all Flamingo Estate UI component and page files
into the Next.js project at /workspaces/premium-flamingo-ui
"""
import os

BASE = "/workspaces/premium-flamingo-ui"
SRC  = f"{BASE}/src"
COMP = f"{SRC}/components"
APP  = f"{SRC}/app"

os.makedirs(COMP, exist_ok=True)
os.makedirs(f"{APP}/shop", exist_ok=True)
os.makedirs(f"{APP}/shop/[slug]", exist_ok=True)
os.makedirs(f"{APP}/about", exist_ok=True)
os.makedirs(f"{APP}/journal", exist_ok=True)
os.makedirs(f"{APP}/journal/[slug]", exist_ok=True)
os.makedirs(f"{BASE}/public/images", exist_ok=True)

# ─────────────────────────────────────────────
# DATA: Mock products
# ─────────────────────────────────────────────
MOCK_DATA = '''"use client"

export interface Product {
  id: string
  name: string
  description: string
  price: string
  badge?: string
  rating: number
  reviews: number
  imageUrl: string
  slug: string
  category: string
}

export const products: Product[] = [
  {
    id: "1",
    name: "Heirloom Tomato Candle",
    description: "Our most beloved scent — sun-warmed tomato vines and fresh earth.",
    price: "$64.00",
    badge: "Best Seller",
    rating: 4.9,
    reviews: 1111,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/Tomato_Candle_Front_8oz_35c207ac-da46-47bc-91c4-c545072c0e88.png?crop=center&height=600&width=600",
    slug: "heirloom-tomato-candle",
    category: "candles",
  },
  {
    id: "2",
    name: "Jasmine & Rose Rich Cream",
    description: "A deeply nourishing body cream with jasmine absolute and damask rose.",
    price: "$58.00",
    badge: "New",
    rating: 4.8,
    reviews: 342,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/jasmine_rich_cream_-_hero.png?crop=center&height=600&width=600",
    slug: "jasmine-rose-rich-cream",
    category: "bath-body",
  },
  {
    id: "3",
    name: "Seasonal Farm Box",
    description: "A curated selection of produce, pantry goods, and botanicals from the estate.",
    price: "$95.00",
    badge: "Limited Edition",
    rating: 4.9,
    reviews: 528,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/2--1_77c1a508-0af7-483f-8a9b-93da9ef30377.jpg?crop=center&height=600&width=600",
    slug: "seasonal-farm-box",
    category: "pantry",
  },
  {
    id: "4",
    name: "Bergamot & Neroli Hand Wash",
    description: "A luxurious foaming hand wash with cold-pressed bergamot and neroli blossom.",
    price: "$28.00",
    rating: 4.7,
    reviews: 891,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/3--1_79e733fc-0a75-44e3-a9e2-f1f0070292f5.jpg?crop=center&height=600&width=600",
    slug: "bergamot-neroli-hand-wash",
    category: "bath-body",
  },
  {
    id: "5",
    name: "Estate Honey",
    description: "Raw, unfiltered honey harvested from our Melipona bee sanctuary.",
    price: "$42.00",
    badge: "Best Seller",
    rating: 5.0,
    reviews: 267,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/3--2_7ae80ed6-825d-4d44-84fd-b83d83ee412b.jpg?crop=center&height=600&width=600",
    slug: "estate-honey",
    category: "pantry",
  },
  {
    id: "6",
    name: "Rose Geranium Body Oil",
    description: "A silky dry oil that absorbs instantly, leaving skin luminous and fragrant.",
    price: "$52.00",
    rating: 4.8,
    reviews: 445,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/3--3_2e1a4f67-e3a7-4c93-a1f4-73bea9e11a86.jpg?crop=center&height=600&width=600",
    slug: "rose-geranium-body-oil",
    category: "bath-body",
  },
  {
    id: "7",
    name: "Lemon Verbena Candle",
    description: "Bright, citrus-forward and herbaceous — the scent of a summer afternoon.",
    price: "$64.00",
    rating: 4.8,
    reviews: 612,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/19106_flamingoestate_12-12-19_334_3.jpg?crop=center&height=600&width=600",
    slug: "lemon-verbena-candle",
    category: "candles",
  },
  {
    id: "8",
    name: "Gift Set: The Essentials",
    description: "Our most beloved products, beautifully packaged for gifting.",
    price: "$148.00",
    badge: "Best Seller",
    rating: 4.9,
    reviews: 389,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/Blossoming_Camilia_2_3dd2f4c6-1081-4ff7-a1e4-275eb67106f6.jpg?crop=center&height=600&width=600",
    slug: "gift-set-essentials",
    category: "gifts",
  },
]

export const journalArticles = [
  {
    id: "1",
    title: "A Conversation with Martha Stewart",
    excerpt: "We sat down with Martha to talk about the art of slow living, the garden, and what it means to truly be home.",
    category: "READ",
    date: "February 2026",
    imageUrl: "https://flamingoestate.com/cdn/shop/articles/SnapInsta.to_467418411_18469554127061828_5771619301927739325_n_1d9100ca-e3f7-4d17-b6d2-3fe6b82ec338.jpg?v=1766166323&width=1800",
    slug: "a-conversation-with-martha-stewart",
  },
  {
    id: "2",
    title: "The Melipona Bee Project",
    excerpt: "How we are working to protect one of the world's most ancient and endangered bee species.",
    category: "READ",
    date: "January 2026",
    imageUrl: "https://flamingoestate.com/cdn/shop/files/2_FlamingoEstate_hdavison8238.jpg?v=1761932935&width=1200",
    slug: "the-melipona-bee-project",
  },
  {
    id: "3",
    title: "Recipes from the Garden: Tomato Season",
    excerpt: "Three recipes celebrating the peak of heirloom tomato season at the estate.",
    category: "READ",
    date: "August 2025",
    imageUrl: "https://flamingoestate.com/cdn/shop/files/CD_Tomato_8oz_4.jpg?v=1769014150&width=1200",
    slug: "recipes-tomato-season",
  },
]
'''

# ─────────────────────────────────────────────
# NAVBAR
# ─────────────────────────────────────────────
NAVBAR = '''"use client"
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
'''

# ─────────────────────────────────────────────
# HERO
# ─────────────────────────────────────────────
HERO = '''"use client"
import { motion } from "framer-motion"
import Link from "next/link"

export default function Hero() {
  return (
    <section className="relative w-full h-screen min-h-[600px] overflow-hidden bg-[#45523E]">
      <div className="absolute inset-0">
        <img
          src="https://flamingoestate.com/cdn/shop/files/jasmine_rich_cream_-_hero.png"
          alt="Flamingo Estate Hero"
          className="w-full h-full object-cover object-center opacity-80"
        />
        <div className="absolute inset-0 bg-gradient-to-b from-black/10 via-transparent to-black/40" />
      </div>
      <div className="relative z-10 flex flex-col items-center justify-end h-full pb-20 md:pb-32 px-6 text-center">
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.2 }}
          className="text-[11px] tracking-[0.18em] uppercase text-white/80 mb-4"
        >
          New Collection
        </motion.p>
        <motion.h1
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.9, delay: 0.35 }}
          className="font-serif text-white text-5xl md:text-7xl lg:text-8xl font-light leading-[1.02] tracking-[-0.02em] max-w-4xl mb-6"
        >
          Power to the Petal
        </motion.h1>
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.5 }}
          className="text-white/85 text-base md:text-lg font-light mb-10 max-w-md"
        >
          Introducing Jasmine &amp; Rose Rich Cream.
        </motion.p>
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.65 }}
        >
          <Link href="/shop" className="inline-block bg-white text-[#45523E] rounded-[10px] px-8 py-3.5 text-[11px] tracking-[0.12em] uppercase hover:bg-[#FCFBF6] transition-colors">
            Shop Jasmine Rich Cream
          </Link>
        </motion.div>
      </div>
    </section>
  )
}
'''

# ─────────────────────────────────────────────
# BRAND STORY
# ─────────────────────────────────────────────
BRAND_STORY = '''"use client"
import { motion } from "framer-motion"
import { useInView } from "framer-motion"
import { useRef } from "react"

export default function BrandStory() {
  const ref = useRef(null)
  const inView = useInView(ref, { once: true, margin: "-100px" })

  return (
    <section ref={ref} className="w-full bg-[#FCFBF6] py-24 md:py-32 px-6">
      <div className="max-w-[720px] mx-auto text-center">
        <motion.p
          initial={{ opacity: 0, y: 16 }}
          animate={inView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.7 }}
          className="text-[11px] tracking-[0.18em] uppercase text-[#45523E] mb-6"
        >
          The Estate
        </motion.p>
        <motion.h2
          initial={{ opacity: 0, y: 24 }}
          animate={inView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.8, delay: 0.1 }}
          className="font-serif text-[#45523E] text-4xl md:text-5xl lg:text-6xl font-light leading-[1.08] tracking-[-0.01em] mb-8"
        >
          This is the home of radical pleasure.
        </motion.h2>
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={inView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.8, delay: 0.2 }}
          className="text-[#45523E]/80 text-lg font-light leading-relaxed mb-6"
        >
          Flamingo Estate is a 7-acre urban farm and garden in the hills of Los Angeles. We grow, forage, and craft products that celebrate the beauty of the natural world — from heirloom tomato candles to estate honey harvested by ancient Melipona bees.
        </motion.p>
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={inView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.8, delay: 0.3 }}
          className="text-[#45523E]/70 text-base font-light leading-relaxed"
        >
          Every product is a love letter to the land — made with intention, grown with care, and designed to bring the pleasure of the garden into your daily life.
        </motion.p>
      </div>
    </section>
  )
}
'''

# ─────────────────────────────────────────────
# EDITORIAL IMAGE
# ─────────────────────────────────────────────
EDITORIAL_IMAGE = '''"use client"
import { motion } from "framer-motion"
import { useInView } from "framer-motion"
import { useRef } from "react"
import Link from "next/link"

interface EditorialImageProps {
  label?: string
  heading: string
  body?: string
  ctaText?: string
  ctaHref?: string
  imageUrl: string
  imageAlt?: string
  reverse?: boolean
}

export default function EditorialImage({
  label,
  heading,
  body,
  ctaText,
  ctaHref = "/shop",
  imageUrl,
  imageAlt = "",
  reverse = false,
}: EditorialImageProps) {
  const ref = useRef(null)
  const inView = useInView(ref, { once: true, margin: "-80px" })

  return (
    <section ref={ref} className="w-full bg-[#FCFBF6] py-16 md:py-24">
      <div className={`max-w-[1280px] mx-auto px-6 md:px-12 flex flex-col ${reverse ? "md:flex-row-reverse" : "md:flex-row"} gap-8 md:gap-16 items-center`}>
        <motion.div
          initial={{ opacity: 0, x: reverse ? 40 : -40 }}
          animate={inView ? { opacity: 1, x: 0 } : {}}
          transition={{ duration: 0.9 }}
          className="w-full md:w-1/2 aspect-[4/5] overflow-hidden rounded-[10px]"
        >
          <img src={imageUrl} alt={imageAlt} className="w-full h-full object-cover transition-transform duration-700 hover:scale-105" />
        </motion.div>
        <motion.div
          initial={{ opacity: 0, x: reverse ? -40 : 40 }}
          animate={inView ? { opacity: 1, x: 0 } : {}}
          transition={{ duration: 0.9, delay: 0.15 }}
          className="w-full md:w-1/2 flex flex-col justify-center py-8"
        >
          {label && <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E] mb-5">{label}</p>}
          <h2 className="font-serif text-[#45523E] text-3xl md:text-4xl lg:text-5xl font-light leading-[1.1] tracking-[-0.01em] mb-6">{heading}</h2>
          {body && <p className="text-[#45523E]/75 text-base md:text-lg font-light leading-relaxed mb-8">{body}</p>}
          {ctaText && (
            <Link href={ctaHref} className="inline-block self-start bg-[#A32121] text-white rounded-[10px] px-7 py-3 text-[11px] tracking-[0.12em] uppercase hover:opacity-88 transition-opacity">
              {ctaText}
            </Link>
          )}
        </motion.div>
      </div>
    </section>
  )
}
'''

# ─────────────────────────────────────────────
# PRODUCT GRID
# ─────────────────────────────────────────────
PRODUCT_GRID = '''"use client"
import { motion } from "framer-motion"
import { useInView } from "framer-motion"
import { useRef } from "react"
import Link from "next/link"
import { products } from "@/lib/data"

interface ProductGridProps {
  title?: string
  limit?: number
  category?: string
}

export default function ProductGrid({ title = "Most Loved", limit = 8, category }: ProductGridProps) {
  const ref = useRef(null)
  const inView = useInView(ref, { once: true, margin: "-60px" })

  const filtered = category ? products.filter((p) => p.category === category) : products
  const items = filtered.slice(0, limit)

  return (
    <section ref={ref} className="w-full bg-[#FCFBF6] py-16 md:py-24 px-6 md:px-12">
      <div className="max-w-[1280px] mx-auto">
        <motion.div
          initial={{ opacity: 0, y: 16 }}
          animate={inView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.7 }}
          className="flex items-center justify-between mb-10 md:mb-14"
        >
          <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]">{title}</p>
          <Link href="/shop" className="text-sm text-[#45523E] underline underline-offset-4 hover:opacity-60 transition-opacity">View All</Link>
        </motion.div>
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 md:gap-6">
          {items.map((product, i) => (
            <motion.div
              key={product.id}
              initial={{ opacity: 0, y: 24 }}
              animate={inView ? { opacity: 1, y: 0 } : {}}
              transition={{ duration: 0.6, delay: i * 0.07 }}
            >
              <Link href={`/shop/${product.slug}`} className="group block">
                <div className="relative aspect-square overflow-hidden rounded-[10px] bg-[#F5F0E8] mb-3">
                  {product.badge && (
                    <span className="absolute top-3 left-3 z-10 bg-[#FCFBF6] text-[#45523E] text-[10px] tracking-[0.1em] uppercase px-2.5 py-1 rounded-full">
                      {product.badge}
                    </span>
                  )}
                  <img
                    src={product.imageUrl}
                    alt={product.name}
                    className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
                  />
                </div>
                <div className="px-0.5">
                  <h3 className="text-[#45523E] text-sm font-medium leading-snug mb-1">{product.name}</h3>
                  <p className="text-[#45523E]/60 text-xs leading-snug mb-2 line-clamp-2">{product.description}</p>
                  <div className="flex items-center gap-1.5 mb-2">
                    <span className="text-[#A32121] text-xs">{"★".repeat(Math.round(product.rating))}</span>
                    <span className="text-[#45523E]/50 text-xs">{product.rating} ({product.reviews})</span>
                  </div>
                  <p className="text-[#45523E] text-sm font-medium">{product.price}</p>
                </div>
              </Link>
              <button className="mt-3 w-full bg-[#45523E] text-white rounded-[10px] py-2.5 text-[11px] tracking-[0.1em] uppercase hover:opacity-85 transition-opacity">
                Add to Basket
              </button>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}
'''

# ─────────────────────────────────────────────
# GALLERY
# ─────────────────────────────────────────────
GALLERY = '''"use client"
import { motion } from "framer-motion"
import { useInView } from "framer-motion"
import { useRef } from "react"

const galleryImages = [
  { src: "https://flamingoestate.com/cdn/shop/files/2--1_77c1a508-0af7-483f-8a9b-93da9ef30377.jpg?v=1675898511&width=1400", alt: "The Estate Garden", span: "row-span-2" },
  { src: "https://flamingoestate.com/cdn/shop/files/3--1_79e733fc-0a75-44e3-a9e2-f1f0070292f5.jpg", alt: "Estate Botanicals", span: "" },
  { src: "https://flamingoestate.com/cdn/shop/files/3--2_7ae80ed6-825d-4d44-84fd-b83d83ee412b.jpg", alt: "Estate Harvest", span: "" },
  { src: "https://flamingoestate.com/cdn/shop/files/3--3_2e1a4f67-e3a7-4c93-a1f4-73bea9e11a86.jpg", alt: "Estate Products", span: "row-span-2" },
  { src: "https://flamingoestate.com/cdn/shop/files/19106_flamingoestate_12-12-19_334_3.jpg", alt: "Flamingo Estate Life", span: "" },
  { src: "https://flamingoestate.com/cdn/shop/files/2_FlamingoEstate_hdavison8238.jpg?v=1761932935&width=1200", alt: "The Garden", span: "" },
]

export default function Gallery() {
  const ref = useRef(null)
  const inView = useInView(ref, { once: true, margin: "-80px" })

  return (
    <section ref={ref} className="w-full bg-[#F5F0E8] py-16 md:py-24 px-6 md:px-12">
      <div className="max-w-[1280px] mx-auto">
        <motion.div
          initial={{ opacity: 0, y: 16 }}
          animate={inView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.7 }}
          className="text-center mb-12"
        >
          <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E] mb-3">The Estate</p>
          <h2 className="font-serif text-[#45523E] text-3xl md:text-4xl font-light">Life at Flamingo Estate</h2>
        </motion.div>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-3 md:gap-4 auto-rows-[280px] md:auto-rows-[320px]">
          {galleryImages.map((img, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, scale: 0.96 }}
              animate={inView ? { opacity: 1, scale: 1 } : {}}
              transition={{ duration: 0.7, delay: i * 0.08 }}
              className={`overflow-hidden rounded-[10px] ${img.span}`}
            >
              <img src={img.src} alt={img.alt} className="w-full h-full object-cover hover:scale-105 transition-transform duration-700" />
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}
'''

# ─────────────────────────────────────────────
# NEWSLETTER
# ─────────────────────────────────────────────
NEWSLETTER = '''"use client"
import { useState } from "react"
import { motion } from "framer-motion"
import { useInView } from "framer-motion"
import { useRef } from "react"

export default function Newsletter() {
  const [email, setEmail] = useState("")
  const [submitted, setSubmitted] = useState(false)
  const ref = useRef(null)
  const inView = useInView(ref, { once: true, margin: "-80px" })

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (email) setSubmitted(true)
  }

  return (
    <section ref={ref} className="w-full bg-[#45523E] py-20 md:py-28 px-6">
      <div className="max-w-[600px] mx-auto text-center">
        <motion.p
          initial={{ opacity: 0, y: 16 }}
          animate={inView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.7 }}
          className="text-[11px] tracking-[0.18em] uppercase text-white/60 mb-4"
        >
          The Dirt
        </motion.p>
        <motion.h2
          initial={{ opacity: 0, y: 24 }}
          animate={inView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.8, delay: 0.1 }}
          className="font-serif text-white text-4xl md:text-5xl font-light leading-[1.1] mb-5"
        >
          Get The Dirt
        </motion.h2>
        <motion.p
          initial={{ opacity: 0, y: 16 }}
          animate={inView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.8, delay: 0.2 }}
          className="text-white/70 text-base font-light mb-10"
        >
          Every Friday, a letter from the garden. Plus, 10% off your first purchase.
        </motion.p>
        {submitted ? (
          <motion.p initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="text-white text-lg font-light">
            Thank you — welcome to the garden.
          </motion.p>
        ) : (
          <motion.form
            initial={{ opacity: 0, y: 16 }}
            animate={inView ? { opacity: 1, y: 0 } : {}}
            transition={{ duration: 0.8, delay: 0.3 }}
            onSubmit={handleSubmit}
            className="flex flex-col sm:flex-row gap-3 max-w-md mx-auto"
          >
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="Your email address"
              required
              className="flex-1 bg-white/10 border border-white/30 rounded-[10px] px-4 py-3 text-white placeholder-white/50 text-sm focus:outline-none focus:border-white/60 transition-colors"
            />
            <button
              type="submit"
              className="bg-white text-[#45523E] rounded-[10px] px-6 py-3 text-[11px] tracking-[0.12em] uppercase hover:bg-[#FCFBF6] transition-colors whitespace-nowrap"
            >
              Subscribe
            </button>
          </motion.form>
        )}
      </div>
    </section>
  )
}
'''

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
FOOTER = '''"use client"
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
'''

# ─────────────────────────────────────────────
# PRESS BAR
# ─────────────────────────────────────────────
PRESS_BAR = '''"use client"
import { motion } from "framer-motion"
import { useInView } from "framer-motion"
import { useRef } from "react"

const pressLogos = ["Vogue", "The New York Times", "GQ", "Harper's Bazaar", "New York Magazine", "Wirecutter"]

export default function PressBar() {
  const ref = useRef(null)
  const inView = useInView(ref, { once: true, margin: "-40px" })

  return (
    <section ref={ref} className="w-full bg-[#F5F0E8] py-10 px-6 overflow-hidden">
      <motion.div
        initial={{ opacity: 0 }}
        animate={inView ? { opacity: 1 } : {}}
        transition={{ duration: 0.8 }}
        className="max-w-[1280px] mx-auto"
      >
        <p className="text-center text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-6">As featured in</p>
        <div className="flex items-center justify-center flex-wrap gap-8 md:gap-12">
          {pressLogos.map((logo, i) => (
            <motion.span
              key={logo}
              initial={{ opacity: 0, y: 10 }}
              animate={inView ? { opacity: 1, y: 0 } : {}}
              transition={{ duration: 0.5, delay: i * 0.08 }}
              className="font-serif text-[#45523E]/50 text-sm md:text-base tracking-wide italic"
            >
              {logo}
            </motion.span>
          ))}
        </div>
      </motion.div>
    </section>
  )
}
'''

# ─────────────────────────────────────────────
# HOMEPAGE (page.tsx)
# ─────────────────────────────────────────────
HOME_PAGE = '''import Navbar from "@/components/Navbar"
import Hero from "@/components/Hero"
import BrandStory from "@/components/BrandStory"
import PressBar from "@/components/PressBar"
import EditorialImage from "@/components/EditorialImage"
import ProductGrid from "@/components/ProductGrid"
import Gallery from "@/components/Gallery"
import Newsletter from "@/components/Newsletter"
import Footer from "@/components/Footer"

export default function HomePage() {
  return (
    <main className="bg-[#FCFBF6] min-h-screen">
      <Navbar />
      <Hero />
      <PressBar />
      <BrandStory />
      <EditorialImage
        label="The Jasmine & Rose Collection"
        heading="Power to the Petal"
        body="Introducing our most luxurious body care collection yet — jasmine absolute and damask rose, cold-pressed and crafted at the estate."
        ctaText="Shop the Collection"
        ctaHref="/shop"
        imageUrl="https://flamingoestate.com/cdn/shop/files/jasmine_rich_cream_-_hero.png"
        imageAlt="Jasmine and Rose Collection"
      />
      <ProductGrid title="Most Loved" limit={4} />
      <EditorialImage
        label="Our Place in Culture"
        heading="A lush hedonistic playground."
        body="Flamingo Estate has been celebrated by Vogue, The New York Times, GQ, and Harper's Bazaar as a defining voice in the new luxury — one rooted in the earth, not the ether."
        ctaText="Read Our Story"
        ctaHref="/about"
        imageUrl="https://flamingoestate.com/cdn/shop/files/2--1_77c1a508-0af7-483f-8a9b-93da9ef30377.jpg?v=1675898511&width=1400"
        imageAlt="Flamingo Estate Story"
        reverse={true}
      />
      <ProductGrid title="Bath & Body Favorites" limit={4} category="bath-body" />
      <Gallery />
      <ProductGrid title="From the Pantry" limit={4} category="pantry" />
      <Newsletter />
      <Footer />
    </main>
  )
}
'''

# ─────────────────────────────────────────────
# SHOP PAGE
# ─────────────────────────────────────────────
SHOP_PAGE = '''"use client"
import { useState } from "react"
import Navbar from "@/components/Navbar"
import Footer from "@/components/Footer"
import { products } from "@/lib/data"
import Link from "next/link"

const categories = ["All", "candles", "bath-body", "pantry", "gifts"]

export default function ShopPage() {
  const [activeCategory, setActiveCategory] = useState("All")

  const filtered = activeCategory === "All"
    ? products
    : products.filter((p) => p.category === activeCategory)

  return (
    <main className="bg-[#FCFBF6] min-h-screen">
      <Navbar />
      <div className="max-w-[1280px] mx-auto px-6 md:px-12 pt-16 pb-24">
        <div className="text-center mb-12">
          <h1 className="font-serif text-[#45523E] text-4xl md:text-5xl font-light mb-4">Daily essentials for a well-lived life.</h1>
          <p className="text-[#45523E]/60 text-base">Grown, foraged, and crafted at Flamingo Estate.</p>
        </div>
        <div className="flex items-center gap-3 flex-wrap mb-10">
          {categories.map((cat) => (
            <button key={cat} onClick={() => setActiveCategory(cat)}
              className={`px-5 py-2 rounded-full text-[11px] tracking-[0.1em] uppercase border transition-colors ${
                activeCategory === cat
                  ? "bg-[#45523E] text-white border-[#45523E]"
                  : "bg-transparent text-[#45523E] border-[#D4C5A9] hover:border-[#45523E]"
              }`}>
              {cat === "bath-body" ? "Bath & Body" : cat.charAt(0).toUpperCase() + cat.slice(1)}
            </button>
          ))}
        </div>
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 md:gap-6">
          {filtered.map((product) => (
            <div key={product.id}>
              <Link href={`/shop/${product.slug}`} className="group block">
                <div className="relative aspect-square overflow-hidden rounded-[10px] bg-[#F5F0E8] mb-3">
                  {product.badge && (
                    <span className="absolute top-3 left-3 z-10 bg-[#FCFBF6] text-[#45523E] text-[10px] tracking-[0.1em] uppercase px-2.5 py-1 rounded-full">
                      {product.badge}
                    </span>
                  )}
                  <img src={product.imageUrl} alt={product.name} className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105" />
                </div>
                <h3 className="text-[#45523E] text-sm font-medium leading-snug mb-1">{product.name}</h3>
                <p className="text-[#45523E]/60 text-xs leading-snug mb-2 line-clamp-2">{product.description}</p>
                <p className="text-[#45523E] text-sm font-medium">{product.price}</p>
              </Link>
              <button className="mt-3 w-full bg-[#45523E] text-white rounded-[10px] py-2.5 text-[11px] tracking-[0.1em] uppercase hover:opacity-85 transition-opacity">
                Add to Basket
              </button>
            </div>
          ))}
        </div>
      </div>
      <Footer />
    </main>
  )
}
'''

# ─────────────────────────────────────────────
# PRODUCT DETAIL PAGE
# ─────────────────────────────────────────────
PRODUCT_PAGE = '''"use client"
import { products } from "@/lib/data"
import Navbar from "@/components/Navbar"
import Footer from "@/components/Footer"
import ProductGrid from "@/components/ProductGrid"
import { notFound } from "next/navigation"

export default function ProductPage({ params }: { params: { slug: string } }) {
  const product = products.find((p) => p.slug === params.slug)
  if (!product) return notFound()

  return (
    <main className="bg-[#FCFBF6] min-h-screen">
      <Navbar />
      <div className="max-w-[1280px] mx-auto px-6 md:px-12 py-12 md:py-20">
        <div className="flex flex-col md:flex-row gap-10 md:gap-16">
          {/* Gallery */}
          <div className="w-full md:w-1/2">
            <div className="aspect-square overflow-hidden rounded-[10px] bg-[#F5F0E8]">
              <img src={product.imageUrl} alt={product.name} className="w-full h-full object-cover" />
            </div>
            <div className="flex gap-2 mt-3">
              {[product.imageUrl, product.imageUrl, product.imageUrl].map((img, i) => (
                <div key={i} className="w-20 h-20 rounded-[6px] overflow-hidden bg-[#F5F0E8] border border-[#D4C5A9]">
                  <img src={img} alt="" className="w-full h-full object-cover" />
                </div>
              ))}
            </div>
          </div>
          {/* Info */}
          <div className="w-full md:w-1/2 flex flex-col justify-start pt-2">
            {product.badge && (
              <span className="inline-block bg-[#F5F0E8] text-[#45523E] text-[10px] tracking-[0.1em] uppercase px-3 py-1 rounded-full mb-4 self-start">
                {product.badge}
              </span>
            )}
            <h1 className="font-serif text-[#45523E] text-3xl md:text-4xl font-light leading-tight mb-3">{product.name}</h1>
            <div className="flex items-center gap-2 mb-4">
              <span className="text-[#A32121] text-sm">{"★".repeat(Math.round(product.rating))}</span>
              <span className="text-[#45523E]/50 text-sm">{product.rating} Stars, {product.reviews} Reviews</span>
            </div>
            <p className="text-[#45523E]/70 text-base font-light leading-relaxed mb-6">{product.description}</p>
            <div className="flex flex-col gap-3 mb-6">
              <label className="flex items-center gap-3 cursor-pointer">
                <input type="radio" name="purchase" defaultChecked className="accent-[#45523E]" />
                <span className="text-sm text-[#45523E]">Subscribe every 4 weeks — <strong>{product.price}</strong> <span className="text-[#45523E]/50 line-through ml-1">{product.price}</span></span>
              </label>
              <label className="flex items-center gap-3 cursor-pointer">
                <input type="radio" name="purchase" className="accent-[#45523E]" />
                <span className="text-sm text-[#45523E]">One-time — {product.price}</span>
              </label>
            </div>
            <p className="text-2xl font-medium text-[#45523E] mb-6">{product.price}</p>
            <button className="w-full bg-[#45523E] text-white rounded-[10px] py-4 text-[11px] tracking-[0.12em] uppercase hover:opacity-85 transition-opacity mb-4">
              Add to Basket
            </button>
            <div className="border-t border-[#D4C5A9] mt-4 pt-4 flex flex-col gap-3">
              {["Fragrance Notes", "How to Use", "Our Impact", "Details"].map((section) => (
                <details key={section} className="group">
                  <summary className="flex items-center justify-between cursor-pointer py-2 text-sm text-[#45523E] tracking-wide list-none">
                    {section}
                    <span className="text-[#45523E]/50 group-open:rotate-45 transition-transform">+</span>
                  </summary>
                  <p className="text-sm text-[#45523E]/60 font-light pb-3 leading-relaxed">
                    Detailed information about {section.toLowerCase()} will be available here.
                  </p>
                </details>
              ))}
            </div>
          </div>
        </div>
      </div>
      <div className="border-t border-[#D4C5A9]">
        <ProductGrid title="Pairs Better With" limit={4} />
      </div>
      <Footer />
    </main>
  )
}
'''

# ─────────────────────────────────────────────
# ABOUT PAGE
# ─────────────────────────────────────────────
ABOUT_PAGE = '''import Navbar from "@/components/Navbar"
import Footer from "@/components/Footer"
import Newsletter from "@/components/Newsletter"
import Gallery from "@/components/Gallery"

export default function AboutPage() {
  return (
    <main className="bg-[#FCFBF6] min-h-screen">
      <Navbar />
      <section className="w-full py-20 md:py-28 px-6 text-center">
        <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-5">The Estate</p>
        <h1 className="font-serif text-[#45523E] text-5xl md:text-6xl lg:text-7xl font-light leading-[1.05] tracking-[-0.02em] max-w-3xl mx-auto mb-8">
          This is the home of radical pleasure.
        </h1>
      </section>
      <div className="w-full aspect-[21/9] overflow-hidden">
        <img
          src="https://flamingoestate.com/cdn/shop/files/2--1_77c1a508-0af7-483f-8a9b-93da9ef30377.jpg?v=1675898511&width=1400"
          alt="Flamingo Estate"
          className="w-full h-full object-cover"
        />
      </div>
      <section className="max-w-[720px] mx-auto px-6 py-20 md:py-28">
        <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-6">Field Notes</p>
        <h2 className="font-serif text-[#45523E] text-3xl md:text-4xl font-light leading-[1.15] mb-8">Welcome Home.</h2>
        <div className="flex flex-col gap-5 text-[#45523E]/75 text-base font-light leading-relaxed">
          <p>Flamingo Estate is a 7-acre urban farm and garden in the hills of Los Angeles, California. It is a place where the ancient and the modern coexist — where heirloom tomatoes grow alongside rare botanicals, where bees from a 2,000-year-old lineage make honey in hand-carved log hives.</p>
          <p>We believe that beauty is not a luxury — it is a necessity. That the pleasure of a well-made candle, a perfectly ripe tomato, or a fragrant body oil is not trivial. It is, in fact, the point.</p>
          <p>Every product we make is a love letter to the land. We grow, forage, and craft with intention — honoring the cycles of the earth and the wisdom of those who came before us.</p>
        </div>
      </section>
      <div className="w-full overflow-hidden">
        <img
          src="https://flamingoestate.com/cdn/shop/files/3--1_79e733fc-0a75-44e3-a9e2-f1f0070292f5.jpg"
          alt="Estate Life"
          className="w-full h-[60vh] object-cover"
        />
      </div>
      <section className="max-w-[720px] mx-auto px-6 py-20">
        <h2 className="font-serif text-[#45523E] text-3xl md:text-4xl font-light leading-[1.15] mb-8">The Projects</h2>
        <div className="flex flex-col gap-5 text-[#45523E]/75 text-base font-light leading-relaxed">
          <p>The Melipona Bee Project protects one of the world&apos;s most ancient and endangered bee species — a stingless bee revered by the Maya for over 2,000 years. We maintain a sanctuary of Melipona hives at the estate and donate a portion of every honey sale to conservation efforts in the Yucatán.</p>
          <p>The Jalama Canyon Project is our commitment to land stewardship on the California coast — restoring native plant habitats and supporting the return of indigenous species to the land.</p>
        </div>
      </section>
      <Gallery />
      <Newsletter />
      <Footer />
    </main>
  )
}
'''

# ─────────────────────────────────────────────
# JOURNAL PAGE
# ─────────────────────────────────────────────
JOURNAL_PAGE = '''import Navbar from "@/components/Navbar"
import Footer from "@/components/Footer"
import { journalArticles } from "@/lib/data"
import Link from "next/link"

export default function JournalPage() {
  return (
    <main className="bg-[#FCFBF6] min-h-screen">
      <Navbar />
      <div className="max-w-[1280px] mx-auto px-6 md:px-12 pt-16 pb-24">
        <div className="text-center mb-14">
          <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-4">From the Garden</p>
          <h1 className="font-serif text-[#45523E] text-4xl md:text-5xl font-light">Sights &amp; Sounds</h1>
        </div>
        {/* Featured Article */}
        <Link href={`/journal/${journalArticles[0].slug}`} className="group block mb-14">
          <div className="w-full aspect-[16/7] overflow-hidden rounded-[10px] bg-[#F5F0E8] mb-5">
            <img src={journalArticles[0].imageUrl} alt={journalArticles[0].title}
              className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" />
          </div>
          <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-2">{journalArticles[0].category}</p>
          <h2 className="font-serif text-[#45523E] text-3xl md:text-4xl font-light leading-tight mb-3 group-hover:opacity-70 transition-opacity">
            {journalArticles[0].title}
          </h2>
          <p className="text-[#45523E]/60 text-base font-light max-w-2xl">{journalArticles[0].excerpt}</p>
        </Link>
        {/* Article Grid */}
        <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E] mb-8">New on Sights &amp; Sounds</p>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 md:gap-8">
          {journalArticles.slice(1).map((article) => (
            <Link key={article.id} href={`/journal/${article.slug}`} className="group block">
              <div className="aspect-[4/3] overflow-hidden rounded-[10px] bg-[#F5F0E8] mb-4">
                <img src={article.imageUrl} alt={article.title}
                  className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" />
              </div>
              <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-2">{article.category}</p>
              <h3 className="font-serif text-[#45523E] text-xl font-light leading-snug mb-2 group-hover:opacity-70 transition-opacity">{article.title}</h3>
              <p className="text-[#45523E]/55 text-sm font-light line-clamp-2">{article.excerpt}</p>
            </Link>
          ))}
        </div>
      </div>
      <Footer />
    </main>
  )
}
'''

# ─────────────────────────────────────────────
# JOURNAL ARTICLE PAGE
# ─────────────────────────────────────────────
JOURNAL_ARTICLE_PAGE = '''import Navbar from "@/components/Navbar"
import Footer from "@/components/Footer"
import { journalArticles } from "@/lib/data"
import { notFound } from "next/navigation"

export default function JournalArticlePage({ params }: { params: { slug: string } }) {
  const article = journalArticles.find((a) => a.slug === params.slug)
  if (!article) return notFound()

  return (
    <main className="bg-[#FCFBF6] min-h-screen">
      <Navbar />
      <article className="max-w-[720px] mx-auto px-6 py-16 md:py-24">
        <div className="text-center mb-10">
          <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-4">{article.category}</p>
          <h1 className="font-serif text-[#45523E] text-4xl md:text-5xl font-light leading-[1.08] tracking-[-0.01em] mb-5">{article.title}</h1>
          <p className="text-[#45523E]/50 text-sm">{article.date}</p>
          <div className="flex items-center justify-center gap-4 mt-5">
            {["Share", "Save", "Print"].map((action) => (
              <button key={action} className="text-xs text-[#45523E]/50 hover:text-[#45523E] transition-colors tracking-wide uppercase">{action}</button>
            ))}
          </div>
        </div>
        <div className="w-full aspect-[16/9] overflow-hidden rounded-[10px] bg-[#F5F0E8] mb-12">
          <img src={article.imageUrl} alt={article.title} className="w-full h-full object-cover" />
        </div>
        <div className="prose prose-lg max-w-none text-[#45523E]/80 font-light leading-relaxed">
          <p className="text-xl font-light text-[#45523E] leading-relaxed mb-6">{article.excerpt}</p>
          <p>At Flamingo Estate, we believe that the most profound pleasures are the simplest ones. The warmth of afternoon light through a garden window. The scent of jasmine on a summer evening. The weight of a perfectly ripe tomato in your hand.</p>
          <p className="mt-5">These are not small things. These are the things that make a life worth living. And they are the things that inspire everything we make, grow, and share at the estate.</p>
          <p className="mt-5">We invite you to slow down, to notice, and to find your own radical pleasure — wherever you are.</p>
        </div>
      </article>
      <Footer />
    </main>
  )
}
'''

# ─────────────────────────────────────────────
# ROOT LAYOUT
# ─────────────────────────────────────────────
ROOT_LAYOUT = '''import type { Metadata } from "next"
import "./globals.css"

export const metadata: Metadata = {
  title: "Flamingo Estate — Daily Essentials for a Well-Lived Life",
  description: "Flamingo Estate is a 7-acre urban farm and garden in Los Angeles. We grow, forage, and craft products that celebrate the beauty of the natural world.",
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=Jost:wght@300;400;500&display=swap" rel="stylesheet" />
      </head>
      <body className="bg-[#FCFBF6] text-[#45523E] antialiased">
        {children}
      </body>
    </html>
  )
}
'''

# ─────────────────────────────────────────────
# WRITE ALL FILES
# ─────────────────────────────────────────────
files = {
    f"{SRC}/lib/data.ts": MOCK_DATA,
    f"{COMP}/Navbar.tsx": NAVBAR,
    f"{COMP}/Hero.tsx": HERO,
    f"{COMP}/BrandStory.tsx": BRAND_STORY,
    f"{COMP}/EditorialImage.tsx": EDITORIAL_IMAGE,
    f"{COMP}/ProductGrid.tsx": PRODUCT_GRID,
    f"{COMP}/Gallery.tsx": GALLERY,
    f"{COMP}/Newsletter.tsx": NEWSLETTER,
    f"{COMP}/Footer.tsx": FOOTER,
    f"{COMP}/PressBar.tsx": PRESS_BAR,
    f"{APP}/page.tsx": HOME_PAGE,
    f"{APP}/layout.tsx": ROOT_LAYOUT,
    f"{APP}/shop/page.tsx": SHOP_PAGE,
    f"{APP}/shop/[slug]/page.tsx": PRODUCT_PAGE,
    f"{APP}/about/page.tsx": ABOUT_PAGE,
    f"{APP}/journal/page.tsx": JOURNAL_PAGE,
    f"{APP}/journal/[slug]/page.tsx": JOURNAL_ARTICLE_PAGE,
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)
    print(f"Written: {path}")

print("\nAll files written successfully!")
