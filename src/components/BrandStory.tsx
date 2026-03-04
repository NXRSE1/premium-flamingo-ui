"use client"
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
