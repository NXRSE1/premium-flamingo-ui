import type { Metadata } from "next"
import "./globals.css"

export const metadata: Metadata = {
  title: "Flamingo Estate — Daily Essentials for a Well-Lived Life",
  description: "Flamingo Estate is a 7-acre urban farm and garden in Los Angeles. We grow, forage, and craft products that celebrate the beauty of the natural world.",
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=Jost:wght@300;400;500&display=swap" rel="stylesheet" />
      </head>
      <body className="bg-[#FCFBF6] text-[#45523E] antialiased">
        {children}
      </body>
    </html>
  )
}
