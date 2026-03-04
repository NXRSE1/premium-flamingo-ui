"use client"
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
