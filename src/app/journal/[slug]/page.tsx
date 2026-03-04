import Navbar from "@/components/Navbar"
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
