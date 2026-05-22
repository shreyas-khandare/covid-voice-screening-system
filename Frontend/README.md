# COVID Voice Screening Frontend

A modern React + TypeScript frontend for AI-powered COVID-19 voice screening with Tailwind CSS and ShadCN UI components.

## 🚀 Quick Start

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

1. **Navigate to the frontend directory:**
   ```bash
   cd Frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```

The application will be available at `http://localhost:5173`

## 🏗️ Architecture

### Project Structure

```
Frontend/
├── src/
│   ├── App.tsx              # Main application component
│   ├── main.tsx             # Application entry point
│   ├── components/
│   │   ├── Navigation.tsx   # Navigation component
│   │   ├── Home.tsx         # Home page
│   │   ├── Screening.tsx    # Voice screening page
│   │   ├── AboutAI.tsx      # About AI page
│   │   ├── AdminDashboard.tsx # Admin dashboard
│   │   ├── ui/              # ShadCN UI components
│   │   └── figma/
│   │       └── ImageWithFallback.tsx
│   ├── styles/
│   │   └── globals.css      # Global styles
│   └── lib/
│       └── utils.ts         # Utility functions
├── index.html               # HTML template
├── package.json             # Dependencies
├── tailwind.config.js       # Tailwind configuration
├── tsconfig.json            # TypeScript configuration
└── vite.config.ts           # Vite configuration
```

### Tech Stack

- **React 18** - Modern React with hooks
- **TypeScript** - Type-safe JavaScript
- **Vite** - Fast build tool and dev server
- **Tailwind CSS** - Utility-first CSS framework
- **ShadCN UI** - High-quality component library
- **Lucide React** - Beautiful icons
- **Radix UI** - Accessible component primitives

## 🎨 Design System

### Color Palette

```css
/* Primary Colors */
--primary-blue: #3b82f6;
--primary-green: #059669;
--primary-red: #dc2626;
--primary-yellow: #ca8a04;

/* Neutral Colors */
--gray-50: #f8fafc;
--gray-100: #f1f5f9;
--gray-200: #e2e8f0;
--gray-300: #cbd5e1;
--gray-400: #94a3b8;
--gray-500: #64748b;
--gray-600: #475569;
--gray-700: #334155;
--gray-800: #1e293b;
--gray-900: #0f172a;
```

### Components

The application uses ShadCN UI components:

- **Button** - Interactive buttons with variants
- **Card** - Content containers
- **Badge** - Status indicators
- **Progress** - Progress bars
- **Tabs** - Tab navigation
- **Alert** - Notifications and warnings

## 📱 Pages

### 1. Home Page (`/`)

**Features:**
- Hero section with call-to-action
- Feature highlights
- How it works section
- System statistics
- Medical disclaimers

**Components:**
- Hero banner with gradient background
- Feature cards with icons
- Step-by-step process
- Statistics display
- Disclaimer alerts

### 2. Screening Page (`/screening`)

**Features:**
- File upload with drag & drop
- Real-time voice recording
- Audio preview and playback
- AI analysis simulation
- Results display with confidence scores

**Components:**
- Upload interface
- Recording controls
- Audio player
- Analysis progress
- Results cards

### 3. About AI Page (`/about`)

**Features:**
- Model architecture details
- Performance metrics
- Technical implementation
- Privacy and security
- Research validation

**Components:**
- Model overview cards
- Performance metrics
- Feature extraction details
- Privacy highlights
- Research information

### 4. Admin Dashboard (`/admin`)

**Features:**
- System statistics
- File management
- System logs
- Model management
- Health monitoring

**Components:**
- Statistics cards
- Data tables
- Log viewers
- Model information
- Quick actions

## 🎯 Key Features

### Voice Recording

- **Browser-based recording** using MediaRecorder API
- **Real-time feedback** with recording indicators
- **Audio preview** with built-in player
- **Format support** for multiple audio types

### File Upload

- **Drag & drop interface** with visual feedback
- **File validation** for type and size
- **Progress indicators** for upload status
- **Error handling** with user-friendly messages

### AI Analysis Simulation

- **Mock analysis** with realistic timing
- **Progress tracking** with animated progress bars
- **Confidence scoring** with percentage display
- **Result visualization** with color-coded cards

### Responsive Design

- **Mobile-first approach** with responsive breakpoints
- **Touch-friendly interfaces** for mobile devices
- **Adaptive layouts** for different screen sizes
- **Accessibility features** for all users

## 🔧 Development

### Available Scripts

```bash
# Development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Lint code
npm run lint
```

### Adding New Components

1. Create component in `src/components/`
2. Add TypeScript interfaces
3. Use ShadCN UI components
4. Follow naming conventions
5. Add proper documentation

### Styling Guidelines

- Use Tailwind CSS classes
- Follow mobile-first approach
- Use consistent spacing (4px base unit)
- Maintain color consistency
- Ensure accessibility

## 🎨 UI Components

### Custom Components

#### ImageWithFallback
```tsx
<ImageWithFallback
  src="/path/to/image.jpg"
  alt="Description"
  className="w-full h-64"
  fallbackClassName="w-full h-64"
/>
```

#### Navigation
```tsx
<Navigation 
  currentPage="home" 
  onNavigate={(page) => setCurrentPage(page)} 
/>
```

### ShadCN UI Components

All components are available in `src/components/ui/`:

- Button
- Card
- Badge
- Progress
- Tabs
- Alert
- And more...

## 📱 Responsive Design

### Breakpoints

- **Mobile:** < 768px
- **Tablet:** 768px - 1024px
- **Desktop:** > 1024px

### Mobile Optimizations

- Touch-friendly button sizes (44px minimum)
- Swipe gestures for navigation
- Optimized viewport settings
- Performance optimizations

## 🔒 Security & Privacy

### Data Handling

- **No data persistence** - audio files are processed in memory
- **Local processing** - analysis happens client-side
- **Temporary storage** - files are deleted after analysis
- **Privacy-first design** - no external data transmission

### File Validation

- **Type checking** - only audio files allowed
- **Size limits** - maximum 10MB files
- **Format validation** - supported formats only
- **Error handling** - graceful failure handling

## 🧪 Testing

### Manual Testing

1. **File Upload:**
   - Test drag & drop functionality
   - Test file type validation
   - Test size limits

2. **Voice Recording:**
   - Test microphone permissions
   - Test recording start/stop
   - Test audio playback

3. **Analysis:**
   - Test analysis simulation
   - Test progress indicators
   - Test result display

4. **Responsive Design:**
   - Test on different screen sizes
   - Test touch interactions
   - Test navigation

## 🚀 Deployment

### Build for Production

```bash
npm run build
```

### Environment Variables

Create `.env` file for production:

```env
VITE_API_URL=http://localhost:8000
VITE_APP_NAME=COVID Voice Screening
```

### Deployment Options

- **Vercel** - Easy deployment with Vercel CLI
- **Netlify** - Static site hosting
- **GitHub Pages** - Free hosting for open source
- **AWS S3** - Scalable cloud hosting

## 📝 Development Guidelines

### Code Style

- Use TypeScript for all components
- Follow React best practices
- Use functional components with hooks
- Implement proper error boundaries
- Add comprehensive prop types

### Performance

- Use React.memo for expensive components
- Implement lazy loading for large components
- Optimize images and assets
- Minimize bundle size
- Use efficient state management

### Accessibility

- Use semantic HTML elements
- Add ARIA labels where needed
- Ensure keyboard navigation
- Maintain color contrast ratios
- Test with screen readers

## 🤝 Contributing

1. Follow React and TypeScript best practices
2. Use consistent naming conventions
3. Add proper documentation
4. Test all new features
5. Update this README

## 📄 License

This project is for research and educational purposes only.

## ⚠️ Disclaimer

This application is for research and educational purposes only. It should not be used as a substitute for professional medical diagnosis, treatment, or advice. Always consult with qualified healthcare professionals for medical concerns.
