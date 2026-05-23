# COVID Voice Screening Frontend

React + TypeScript frontend for AI-powered COVID-19 voice screening with real-time audio recording, voice analysis, and admin dashboard.

---

## 🚀 Tech Stack

- React
- TypeScript
- Vite
- TailwindCSS
- Axios
- React Router
- ShadCN UI

---

## 🧠 Features

- Voice recording & audio upload
- AI-based COVID voice prediction
- JWT authentication
- Role-based access (User/Admin)
- Real-time confidence score
- Admin dashboard
- Responsive UI

---

## 📂 Project Structure

```plaintext
Frontend/
│
├── src/
├── public/
├── package.json
├── vite.config.ts
└── README.md
```

---

## ⚙️ Installation

```bash
cd Frontend

npm install

npm run dev
```

Frontend runs on:

```plaintext
http://localhost:5173
```

---

## 🔧 Environment Variables

Create a `.env` file:

```env
VITE_BACKEND_URL=http://127.0.0.1:8000
```

---

## 📱 Pages

- Home
- Login
- Screening
- About AI
- Admin Dashboard

---

## 🔐 Demo Credentials

### Admin
```plaintext
Email: admin@gmail.com
Password: admin123
```

### User
```plaintext
Email: user@gmail.com
Password: user123
```

---

## 🏗️ Workflow

```plaintext
User Voice Input
       ↓
React Frontend
       ↓
FastAPI Backend
       ↓
ML Model Prediction
       ↓
Result + Confidence Score
```

---

## ⚠️ Disclaimer

This project is developed for educational and research purposes only and should not be considered a medical diagnosis system.