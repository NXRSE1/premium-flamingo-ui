"use client"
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
