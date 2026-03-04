import Navbar from "@/components/Navbar"
import Footer from "@/components/Footer"
import { journalArticles } from "@/lib/data"
import Link from "next/link"

export default function JournalPage() {
  return (
    <main className="bg-[#FCFBF6] min-h-screen">
      <Navbar />
      <div className="max-w-[1280px] mx-auto px-6 md:px-12 pt-16 pb-24">
        <div className="text-center mb-14">
          <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-4">From the Garden</p>
          <h1 className="font-serif text-[#45523E] text-4xl md:text-5xl font-light">Sights &amp; Sounds</h1>
        </div>
        {/* Featured Article */}
        <Link href={`/journal/${journalArticles[0].slug}`} className="group block mb-14">
          <div className="w-full aspect-[16/7] overflow-hidden rounded-[10px] bg-[#F5F0E8] mb-5">
            <img src={journalArticles[0].imageUrl} alt={journalArticles[0].title}
              className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" />
          </div>
          <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-2">{journalArticles[0].category}</p>
          <h2 className="font-serif text-[#45523E] text-3xl md:text-4xl font-light leading-tight mb-3 group-hover:opacity-70 transition-opacity">
            {journalArticles[0].title}
          </h2>
          <p className="text-[#45523E]/60 text-base font-light max-w-2xl">{journalArticles[0].excerpt}</p>
        </Link>
        {/* Article Grid */}
        <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E] mb-8">New on Sights &amp; Sounds</p>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 md:gap-8">
          {journalArticles.slice(1).map((article) => (
            <Link key={article.id} href={`/journal/${article.slug}`} className="group block">
              <div className="aspect-[4/3] overflow-hidden rounded-[10px] bg-[#F5F0E8] mb-4">
                <img src={article.imageUrl} alt={article.title}
                  className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" />
              </div>
              <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-2">{article.category}</p>
              <h3 className="font-serif text-[#45523E] text-xl font-light leading-snug mb-2 group-hover:opacity-70 transition-opacity">{article.title}</h3>
              <p className="text-[#45523E]/55 text-sm font-light line-clamp-2">{article.excerpt}</p>
            </Link>
          ))}
        </div>
      </div>
      <Footer />
    </main>
  )
}
