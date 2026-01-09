# Next.js Development Skill

## Overview
Next.js is a React-based framework that enables functionality such as server-side rendering and generating static websites. This skill covers best practices, patterns, and techniques for developing applications with Next.js.

## Key Concepts

### App Router vs Pages Router
- **App Router** (recommended for new projects): Uses the `app/` directory structure
- **Pages Router**: Uses the `pages/` directory structure

### File-Based Routing
- Route segments are created using folders
- Special files define routes, layouts, and templates
- Dynamic routes use bracket notation `[param]`
- Catch-all routes use `[...param]`
- Optional catch-all routes use `[[...param]]`

## Core Features

### Server Components (Default)
- Render on the server by default
- Can access backend resources safely
- Support streaming and progressive loading
- More performant by default

### Client Components
- Use `'use client'` directive at the top of the file
- Handle user interactions and state
- Access browser APIs
- Enable interactivity

### Data Fetching
- `async`/`await` for data fetching
- Built-in caching and revalidation
- Streaming data in React components
- Server Actions for mutations

## Best Practices

### Component Organization
```
app/
├── components/
│   ├── ui/           # Reusable UI components
│   ├── forms/        # Form components
│   └── sections/     # Layout sections
├── lib/              # Utilities and constants
├── hooks/            # Custom React hooks
└── types/            # TypeScript definitions
```

### Page Structure
```jsx
// Server Component (default)
import { getData } from '@/lib/data-fetching'

export default async function Page({ params }) {
  const data = await getData(params.id)

  return (
    <div>
      <h1>{data.title}</h1>
      <ClientComponent data={data} />
    </div>
  )
}
```

### Client Component
```jsx
'use client'

import { useState, useEffect } from 'react'

export default function ClientComponent({ data }) {
  const [state, setState] = useState(data)

  return (
    <div>
      {/* Interactive elements */}
    </div>
  )
}
```

## Common Patterns

### Layouts
```jsx
// app/layouts.jsx
export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <nav>Navigation</nav>
        <main>{children}</main>
        <footer>Footer</footer>
      </body>
    </html>
  )
}
```

### Loading UI
```jsx
// app/users/loading.jsx
export default function Loading() {
  return <p>Loading users...</p>
}
```

### Error Boundaries
```jsx
'use client'

export default function Error({ error, reset }) {
  return (
    <div>
      <h2>Something went wrong!</h2>
      <button onClick={() => reset()}>Try again</button>
    </div>
  )
}
```

## Data Fetching Strategies

### Static Generation
- Pre-rendered at build time
- Ideal for content that doesn't change often
- Better performance and SEO

### Server-Side Rendering (SSR)
- Generated on each request
- Fresh data on every visit
- Better for dynamic content

### Incremental Static Regeneration (ISR)
- Statically generated but can be updated after build
- Good balance of performance and freshness

## Environment Variables
```javascript
// .env.local
NEXT_PUBLIC_BASE_URL=http://localhost:3000
DATABASE_URL=postgresql://...
```

Access with `process.env.NEXT_PUBLIC_*` for client-side, others for server-side only.

## Performance Optimization

### Image Optimization
```jsx
import Image from 'next/image'

export default function MyImage() {
  return (
    <Image
      src="/me.png"
      alt="Picture of the author"
      width={500}
      height={500}
    />
  )
}
```

### Font Optimization
```jsx
// app/layout.js
import { Inter } from 'next/font/google'

const inter = Inter({ subsets: ['latin'] })

export default function RootLayout({ children }) {
  return (
    <html className={inter.className}>
      <body>{children}</body>
    </html>
  )
}
```

### Link Prefetching
```jsx
import Link from 'next/link'

export default function Navigation() {
  return (
    <Link href="/dashboard">Dashboard</Link>
  )
}
```

## API Routes
```jsx
// app/api/users/route.js
export async function GET(request) {
  const res = await fetch('https://api.example.com/users')
  const users = await res.json()
  return Response.json({ users })
}

export async function POST(request) {
  const { name, email } = await request.json()
  // Process data
  return Response.json({ success: true })
}
```

## Styling Approaches
- CSS Modules: Automatic scoping
- Tailwind CSS: Utility-first approach
- Styled-jsx: Scoped component styles
- Third-party libraries (styled-components, Emotion)

## Deployment
- Vercel (first-party hosting)
- Node.js server
- Static export
- Docker containers

## Common Commands
- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm start` - Start production server
- `npm run lint` - Run linter

## TypeScript Integration
- Strong typing for props and state
- Type-safe routing
- Auto-generated types for API routes
- Strict mode configuration