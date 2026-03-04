"use client"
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
