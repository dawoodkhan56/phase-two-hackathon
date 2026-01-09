# Todo App Frontend

A modern, professional, highly interactive, and animated frontend for the Todo Full-Stack Web Application built with Next.js 16+, TypeScript, Tailwind CSS, Framer Motion, and Better Auth JWT authentication.

## Features

- 🎨 **Modern UI/UX**: Beautiful neon-themed interface with smooth animations
- 🔐 **Secure Authentication**: JWT-based authentication with Better Auth
- 📱 **Responsive Design**: Works seamlessly on mobile, tablet, and desktop
- 🌙 **Dark/Light Theme**: Toggle between themes with persistent storage
- ⚡ **Fast Performance**: Optimized with Next.js App Router and React best practices
- ♿ **Accessibility**: WCAG 2.1 AA compliant with proper ARIA attributes

## Tech Stack

- **Framework**: Next.js 14 with App Router
- **Language**: TypeScript
- **Styling**: Tailwind CSS with custom neon theme
- **Animations**: Framer Motion
- **Authentication**: Better Auth (JWT)
- **State Management**: React Hooks

## Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

1. Clone the repository
2. Navigate to the frontend directory: `cd frontend`
3. Install dependencies: `npm install` or `yarn install`
4. Create a `.env.local` file based on `.env.example`:

```bash
cp .env.example .env.local
```

5. Start the development server:

```bash
npm run dev
# or
yarn dev
```

6. Open [http://localhost:3000](http://localhost:3000) in your browser

## Environment Variables

- `NEXT_PUBLIC_API_URL`: The URL of your backend API
- `NEXT_PUBLIC_OPENAI_DOMAIN_KEY`: Optional key for future AI features

## Project Structure

```
frontend/
├── app/                 # Next.js App Router pages
│   ├── auth/           # Authentication pages
│   ├── dashboard/      # Dashboard page
│   └── layout.tsx      # Root layout
├── components/         # Reusable UI components
│   ├── ui/            # Core UI components
│   ├── animations/    # Animation wrappers
│   └── theme/         # Theme components
├── lib/               # Utilities and API client
├── hooks/             # Custom React hooks
├── public/            # Static assets
└── styles/            # Global styles
```

## Key Components

- **Task Management**: Create, read, update, and delete tasks with animations
- **Authentication**: Secure login and signup with JWT handling
- **Theme System**: Dark/light mode with persistent settings
- **Responsive Design**: Mobile-first approach with responsive breakpoints
- **Filtering & Sorting**: Organize tasks by status, date, or title

## API Integration

The frontend communicates with the backend via REST API endpoints:

- `GET /api/{user_id}/tasks` - Fetch user tasks
- `POST /api/{user_id}/tasks` - Create new task
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completion

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## License

This project is licensed under the MIT License.