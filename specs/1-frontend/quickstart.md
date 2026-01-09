# Quickstart Guide: Phase II Frontend

## Prerequisites
- Node.js 18+ installed
- npm or yarn package manager
- Access to backend API endpoints
- Git for version control

## Setup Instructions

### 1. Clone and Navigate
```bash
git clone <repository-url>
cd <project-root>
```

### 2. Install Dependencies
```bash
npm install
# or
yarn install
```

### 3. Environment Configuration
Create a `.env.local` file in the project root with the following variables:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_OPENAI_DOMAIN_KEY=<optional-for-future-features>
```

### 4. Run Development Server
```bash
npm run dev
# or
yarn dev
```

The application will be available at http://localhost:3000

## Key Commands

### Development
```bash
npm run dev          # Start development server
npm run build        # Build for production
npm run start        # Start production server
npm run lint         # Run linter
npm run test         # Run tests
```

## Project Structure Overview

### Main Directories
- `app/` - Next.js App Router pages and layouts
- `components/` - Reusable UI components
- `lib/` - Utility functions and API client
- `hooks/` - Custom React hooks
- `styles/` - Global styles and Tailwind configuration

### Key Files
- `app/page.tsx` - Main dashboard/home page
- `components/ui/task-card.tsx` - Individual task display component
- `components/ui/task-list.tsx` - Task list container
- `lib/api.ts` - Centralized API client with JWT handling
- `hooks/use-theme.ts` - Theme management hook

## Getting Started with Development

### Creating New Components
1. Add new components to the appropriate subdirectory in `components/`
2. Follow the pattern established in existing components for consistent styling
3. Use Tailwind CSS classes for styling to maintain consistency
4. Implement Framer Motion for animations where specified in the design

### Working with API
1. All API calls should go through the centralized client in `lib/api.ts`
2. The client automatically attaches JWT tokens to authenticated requests
3. Handle loading and error states appropriately in UI components

### Theming
1. Use the `useTheme` hook to access theme state
2. Apply dark/light variants using Tailwind's dark: prefix
3. Maintain consistent neon styling across all components

### Authentication
1. Protected routes are handled by Better Auth
2. Use the auth hooks provided by Better Auth for session management
3. Redirect unauthenticated users to login page as needed

## Running Tests
```bash
npm run test          # Run all tests
npm run test:watch    # Run tests in watch mode
npm run test:coverage # Generate coverage report
```

## Troubleshooting

### Common Issues
- **API calls failing**: Verify NEXT_PUBLIC_API_URL is correctly set
- **Styling issues**: Check that Tailwind CSS is properly configured
- **Animation problems**: Ensure Framer Motion is correctly imported and used
- **Authentication errors**: Check that Better Auth is properly configured

### Environment Variables
Ensure all required environment variables are set in your `.env.local` file.
Environment variables prefixed with NEXT_PUBLIC_ are available in the browser.

## Next Steps
1. Review the task specifications in `specs/1-frontend/spec.md`
2. Examine the implementation plan in `specs/1-frontend/plan.md`
3. Look at the data model in `specs/1-frontend/data-model.md`
4. Begin implementing components as outlined in the tasks