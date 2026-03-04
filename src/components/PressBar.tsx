"use client"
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
