"use client"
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
