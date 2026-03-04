"use client"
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
