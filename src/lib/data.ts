
export interface Product {
  id: string
  name: string
  description: string
  price: string
  badge?: string
  rating: number
  reviews: number
  imageUrl: string
  slug: string
  category: string
}

export const products: Product[] = [
  {
    id: "1",
    name: "Heirloom Tomato Candle",
    description: "Our most beloved scent — sun-warmed tomato vines and fresh earth.",
    price: "$64.00",
    badge: "Best Seller",
    rating: 4.9,
    reviews: 1111,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/Tomato_Candle_Front_8oz_35c207ac-da46-47bc-91c4-c545072c0e88.png?crop=center&height=600&width=600",
    slug: "heirloom-tomato-candle",
    category: "candles",
  },
  {
    id: "2",
    name: "Jasmine & Rose Rich Cream",
    description: "A deeply nourishing body cream with jasmine absolute and damask rose.",
    price: "$58.00",
    badge: "New",
    rating: 4.8,
    reviews: 342,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/jasmine_rich_cream_-_hero.png?crop=center&height=600&width=600",
    slug: "jasmine-rose-rich-cream",
    category: "bath-body",
  },
  {
    id: "3",
    name: "Seasonal Farm Box",
    description: "A curated selection of produce, pantry goods, and botanicals from the estate.",
    price: "$95.00",
    badge: "Limited Edition",
    rating: 4.9,
    reviews: 528,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/2--1_77c1a508-0af7-483f-8a9b-93da9ef30377.jpg?crop=center&height=600&width=600",
    slug: "seasonal-farm-box",
    category: "pantry",
  },
  {
    id: "4",
    name: "Bergamot & Neroli Hand Wash",
    description: "A luxurious foaming hand wash with cold-pressed bergamot and neroli blossom.",
    price: "$28.00",
    rating: 4.7,
    reviews: 891,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/3--1_79e733fc-0a75-44e3-a9e2-f1f0070292f5.jpg?crop=center&height=600&width=600",
    slug: "bergamot-neroli-hand-wash",
    category: "bath-body",
  },
  {
    id: "5",
    name: "Estate Honey",
    description: "Raw, unfiltered honey harvested from our Melipona bee sanctuary.",
    price: "$42.00",
    badge: "Best Seller",
    rating: 5.0,
    reviews: 267,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/3--2_7ae80ed6-825d-4d44-84fd-b83d83ee412b.jpg?crop=center&height=600&width=600",
    slug: "estate-honey",
    category: "pantry",
  },
  {
    id: "6",
    name: "Rose Geranium Body Oil",
    description: "A silky dry oil that absorbs instantly, leaving skin luminous and fragrant.",
    price: "$52.00",
    rating: 4.8,
    reviews: 445,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/3--3_2e1a4f67-e3a7-4c93-a1f4-73bea9e11a86.jpg?crop=center&height=600&width=600",
    slug: "rose-geranium-body-oil",
    category: "bath-body",
  },
  {
    id: "7",
    name: "Lemon Verbena Candle",
    description: "Bright, citrus-forward and herbaceous — the scent of a summer afternoon.",
    price: "$64.00",
    rating: 4.8,
    reviews: 612,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/19106_flamingoestate_12-12-19_334_3.jpg?crop=center&height=600&width=600",
    slug: "lemon-verbena-candle",
    category: "candles",
  },
  {
    id: "8",
    name: "Gift Set: The Essentials",
    description: "Our most beloved products, beautifully packaged for gifting.",
    price: "$148.00",
    badge: "Best Seller",
    rating: 4.9,
    reviews: 389,
    imageUrl: "https://flamingoestate.com/cdn/shop/files/Blossoming_Camilia_2_3dd2f4c6-1081-4ff7-a1e4-275eb67106f6.jpg?crop=center&height=600&width=600",
    slug: "gift-set-essentials",
    category: "gifts",
  },
]

export const journalArticles = [
  {
    id: "1",
    title: "A Conversation with Martha Stewart",
    excerpt: "We sat down with Martha to talk about the art of slow living, the garden, and what it means to truly be home.",
    category: "READ",
    date: "February 2026",
    imageUrl: "https://flamingoestate.com/cdn/shop/articles/SnapInsta.to_467418411_18469554127061828_5771619301927739325_n_1d9100ca-e3f7-4d17-b6d2-3fe6b82ec338.jpg?v=1766166323&width=1800",
    slug: "a-conversation-with-martha-stewart",
  },
  {
    id: "2",
    title: "The Melipona Bee Project",
    excerpt: "How we are working to protect one of the world's most ancient and endangered bee species.",
    category: "READ",
    date: "January 2026",
    imageUrl: "https://flamingoestate.com/cdn/shop/files/2_FlamingoEstate_hdavison8238.jpg?v=1761932935&width=1200",
    slug: "the-melipona-bee-project",
  },
  {
    id: "3",
    title: "Recipes from the Garden: Tomato Season",
    excerpt: "Three recipes celebrating the peak of heirloom tomato season at the estate.",
    category: "READ",
    date: "August 2025",
    imageUrl: "https://flamingoestate.com/cdn/shop/files/CD_Tomato_8oz_4.jpg?v=1769014150&width=1200",
    slug: "recipes-tomato-season",
  },
]
