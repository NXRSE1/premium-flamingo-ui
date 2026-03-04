import Navbar from "@/components/Navbar"
import Footer from "@/components/Footer"
import Newsletter from "@/components/Newsletter"
import Gallery from "@/components/Gallery"

export default function AboutPage() {
  return (
    <main className="bg-[#FCFBF6] min-h-screen">
      <Navbar />
      <section className="w-full py-20 md:py-28 px-6 text-center">
        <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-5">The Estate</p>
        <h1 className="font-serif text-[#45523E] text-5xl md:text-6xl lg:text-7xl font-light leading-[1.05] tracking-[-0.02em] max-w-3xl mx-auto mb-8">
          This is the home of radical pleasure.
        </h1>
      </section>
      <div className="w-full aspect-[21/9] overflow-hidden">
        <img
          src="https://flamingoestate.com/cdn/shop/files/2--1_77c1a508-0af7-483f-8a9b-93da9ef30377.jpg?v=1675898511&width=1400"
          alt="Flamingo Estate"
          className="w-full h-full object-cover"
        />
      </div>
      <section className="max-w-[720px] mx-auto px-6 py-20 md:py-28">
        <p className="text-[11px] tracking-[0.18em] uppercase text-[#45523E]/60 mb-6">Field Notes</p>
        <h2 className="font-serif text-[#45523E] text-3xl md:text-4xl font-light leading-[1.15] mb-8">Welcome Home.</h2>
        <div className="flex flex-col gap-5 text-[#45523E]/75 text-base font-light leading-relaxed">
          <p>Flamingo Estate is a 7-acre urban farm and garden in the hills of Los Angeles, California. It is a place where the ancient and the modern coexist — where heirloom tomatoes grow alongside rare botanicals, where bees from a 2,000-year-old lineage make honey in hand-carved log hives.</p>
          <p>We believe that beauty is not a luxury — it is a necessity. That the pleasure of a well-made candle, a perfectly ripe tomato, or a fragrant body oil is not trivial. It is, in fact, the point.</p>
          <p>Every product we make is a love letter to the land. We grow, forage, and craft with intention — honoring the cycles of the earth and the wisdom of those who came before us.</p>
        </div>
      </section>
      <div className="w-full overflow-hidden">
        <img
          src="https://flamingoestate.com/cdn/shop/files/3--1_79e733fc-0a75-44e3-a9e2-f1f0070292f5.jpg"
          alt="Estate Life"
          className="w-full h-[60vh] object-cover"
        />
      </div>
      <section className="max-w-[720px] mx-auto px-6 py-20">
        <h2 className="font-serif text-[#45523E] text-3xl md:text-4xl font-light leading-[1.15] mb-8">The Projects</h2>
        <div className="flex flex-col gap-5 text-[#45523E]/75 text-base font-light leading-relaxed">
          <p>The Melipona Bee Project protects one of the world&apos;s most ancient and endangered bee species — a stingless bee revered by the Maya for over 2,000 years. We maintain a sanctuary of Melipona hives at the estate and donate a portion of every honey sale to conservation efforts in the Yucatán.</p>
          <p>The Jalama Canyon Project is our commitment to land stewardship on the California coast — restoring native plant habitats and supporting the return of indigenous species to the land.</p>
        </div>
      </section>
      <Gallery />
      <Newsletter />
      <Footer />
    </main>
  )
}
