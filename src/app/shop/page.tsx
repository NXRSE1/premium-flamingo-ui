"use client"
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
