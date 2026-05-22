# Acoustic COVID Screening System - Design System

## 🎨 Design Overview

Based on the Figma design reference, this system implements a professional medical screening interface with modern UI/UX principles, following the [Figma design system](https://www.figma.com/make/FHOYv5hy5UZFJ6mM63wt2F/Acoustic-COVID-Screening-System--Copy-?node-id=0-1&t=MK4NzOt1Zw0tnYLt-1).

## 📱 Page Structure

### 1. **Main Analysis Page** (`/`)
- **Purpose**: Primary interface for voice analysis
- **Features**: 
  - File upload with drag & drop
  - Real-time voice recording
  - AI analysis with confidence scores
  - Professional medical interface design

### 2. **Dashboard Page** (`/dashboard`)
- **Purpose**: Overview of system statistics and activity
- **Features**:
  - Analytics dashboard with key metrics
  - Recent activity feed
  - Quick action cards
  - System health indicators

### 3. **Results Page** (`/results`)
- **Purpose**: Detailed analysis results and recommendations
- **Features**:
  - Comprehensive result display
  - Analysis details and metadata
  - Medical recommendations
  - Report download functionality

## 🎯 Design Principles

### **Color Palette**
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

### **Typography**
- **Font Family**: Inter (Google Fonts)
- **Weights**: 300, 400, 500, 600, 700
- **Hierarchy**: Clear size and weight differentiation

### **Spacing System**
- **Base Unit**: 4px
- **Common Spacing**: 8px, 12px, 16px, 20px, 24px, 30px, 40px
- **Grid System**: CSS Grid with responsive breakpoints

### **Component Design**

#### **Cards**
```css
.card {
    background: white;
    border-radius: 12px;
    padding: 24px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
    border: 1px solid #e2e8f0;
}
```

#### **Buttons**
```css
.button-primary {
    background: linear-gradient(135deg, #3b82f6, #1d4ed8);
    color: white;
    padding: 12px 24px;
    border-radius: 8px;
    font-weight: 600;
    transition: all 0.3s ease;
}

.button-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(59, 130, 246, 0.3);
}
```

#### **Status Indicators**
- **Success**: Green gradient with check icon
- **Warning**: Red gradient with exclamation icon
- **Info**: Blue gradient with info icon
- **Processing**: Animated spinner with loading text

## 🏗️ Architecture

### **Frontend Structure**
```
templates/
├── index.html          # Main analysis interface
├── dashboard.html      # Analytics dashboard
└── results.html       # Detailed results page
```

### **Backend API Endpoints**
```
GET  /                 # Main analysis page
GET  /dashboard        # Dashboard page
GET  /results         # Results page
POST /analyze         # Audio analysis endpoint
GET  /api/dashboard   # Dashboard data API
GET  /api/activity   # Activity data API
GET  /health         # Health check
GET  /model_info     # Model information
```

## 🎨 UI Components

### **1. Header Section**
- **Gradient Background**: Blue gradient with medical iconography
- **Typography**: Large, bold title with subtitle
- **Navigation**: Contextual action buttons

### **2. Upload Interface**
- **Drag & Drop Area**: Visual feedback with hover states
- **File Validation**: Real-time format and size checking
- **Progress Indicators**: Loading states and success feedback

### **3. Recording Interface**
- **Record Button**: Prominent red gradient with animation
- **Status Indicators**: Real-time recording feedback
- **Audio Preview**: Built-in audio player

### **4. Analysis Results**
- **Result Cards**: Color-coded based on prediction
- **Confidence Scores**: Percentage-based confidence display
- **Detailed Metrics**: Analysis metadata and processing info

### **5. Dashboard Components**
- **Stat Cards**: Key metrics with trend indicators
- **Activity Feed**: Recent actions with timestamps
- **Quick Actions**: Direct navigation to key functions

## 📊 Data Flow

### **Analysis Workflow**
```
1. User Input (Upload/Record)
   ↓
2. File Validation & Processing
   ↓
3. AI Analysis (ML Model)
   ↓
4. Result Processing
   ↓
5. Results Page Display
   ↓
6. Recommendations & Actions
```

### **State Management**
- **Local Storage**: Temporary result storage
- **URL Parameters**: Result data passing
- **Session Management**: User session tracking

## 🔧 Technical Implementation

### **Responsive Design**
```css
/* Mobile First Approach */
@media (max-width: 768px) {
    .content-grid {
        grid-template-columns: 1fr;
    }
    
    .header-content {
        flex-direction: column;
    }
}
```

### **Accessibility Features**
- **ARIA Labels**: Screen reader support
- **Keyboard Navigation**: Full keyboard accessibility
- **Color Contrast**: WCAG AA compliance
- **Focus Indicators**: Clear focus states

### **Performance Optimizations**
- **Lazy Loading**: Images and components
- **Efficient Animations**: CSS transforms and opacity
- **Minimal JavaScript**: Vanilla JS for better performance
- **Optimized Assets**: Compressed images and fonts

## 🎯 User Experience

### **Visual Hierarchy**
1. **Primary Actions**: Large, prominent buttons
2. **Secondary Actions**: Smaller, outlined buttons
3. **Information**: Clear typography with proper spacing
4. **Feedback**: Immediate visual and textual feedback

### **Interaction Design**
- **Hover States**: Subtle animations and color changes
- **Loading States**: Progress indicators and spinners
- **Error Handling**: Clear error messages with solutions
- **Success Feedback**: Confirmation and next steps

### **Medical Interface Standards**
- **Professional Appearance**: Clean, clinical design
- **Clear Information Hierarchy**: Easy to scan and understand
- **Trust Indicators**: Professional branding and disclaimers
- **Accessibility**: Inclusive design for all users

## 🚀 Deployment Features

### **Production Ready**
- **Error Handling**: Comprehensive error management
- **Logging**: Detailed application logging
- **Security**: File validation and sanitization
- **Performance**: Optimized for production use

### **Monitoring & Analytics**
- **Health Checks**: System status monitoring
- **Usage Analytics**: Dashboard statistics
- **Error Tracking**: Comprehensive error logging
- **Performance Metrics**: Response time monitoring

## 📱 Mobile Responsiveness

### **Breakpoints**
- **Desktop**: 1200px and above
- **Tablet**: 768px - 1199px
- **Mobile**: Below 768px

### **Mobile Optimizations**
- **Touch Targets**: Minimum 44px touch areas
- **Swipe Gestures**: Natural mobile interactions
- **Viewport Optimization**: Proper mobile viewport settings
- **Performance**: Optimized for mobile devices

## 🎨 Brand Guidelines

### **Visual Identity**
- **Logo**: Medical stethoscope icon
- **Colors**: Professional medical color scheme
- **Typography**: Clean, readable font choices
- **Imagery**: Medical and technology themes

### **Tone of Voice**
- **Professional**: Medical-grade interface language
- **Clear**: Simple, understandable instructions
- **Reassuring**: Supportive and helpful messaging
- **Accurate**: Precise technical terminology

This design system creates a comprehensive, professional medical screening interface that balances usability, accessibility, and visual appeal while maintaining the highest standards for medical applications.
