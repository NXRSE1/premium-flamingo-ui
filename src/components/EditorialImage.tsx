"use client"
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
