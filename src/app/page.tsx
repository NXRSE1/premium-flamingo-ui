import Navbar from "@/components/Navbar"
import Hero from "@/components/Hero"
import BrandStory from "@/components/BrandStory"
import PressBar from "@/components/PressBar"
import EditorialImage from "@/components/EditorialImage"
import ProductGrid from "@/components/ProductGrid"
import Gallery from "@/components/Gallery"
import Newsletter from "@/components/Newsletter"
import Footer from "@/components/Footer"

export default function HomePage() {
  return (
    <main className="bg-[#FCFBF6] min-h-screen">
      <Navbar />
      <Hero />
      <PressBar />
      <BrandStory />
      <EditorialImage
        label="The Jasmine & Rose Collection"
        heading="Power to the Petal"
        body="Introducing our most luxurious body care collection yet — jasmine absolute and damask rose, cold-pressed and crafted at the estate."
        ctaText="Shop the Collection"
        ctaHref="/shop"
        imageUrl="https://flamingoestate.com/cdn/shop/files/jasmine_rich_cream_-_hero.png"
        imageAlt="Jasmine and Rose Collection"
      />
      <ProductGrid title="Most Loved" limit={4} />
      <EditorialImage
        label="Our Place in Culture"
        heading="A lush hedonistic playground."
        body="Flamingo Estate has been celebrated by Vogue, The New York Times, GQ, and Harper's Bazaar as a defining voice in the new luxury — one rooted in the earth, not the ether."
        ctaText="Read Our Story"
        ctaHref="/about"
        imageUrl="https://flamingoestate.com/cdn/shop/files/2--1_77c1a508-0af7-483f-8a9b-93da9ef30377.jpg?v=1675898511&width=1400"
        imageAlt="Flamingo Estate Story"
        reverse={true}
      />
      <ProductGrid title="Bath & Body Favorites" limit={4} category="bath-body" />
      <Gallery />
      <ProductGrid title="From the Pantry" limit={4} category="pantry" />
      <Newsletter />
      <Footer />
    </main>
  )
}
