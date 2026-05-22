// src/App.tsx
import React from "react";
import { Routes, Route, Navigate } from "react-router-dom";
import Navigation from "./components/Navigation";
import Home from "./components/Home";
import Screening from "./components/Screening";
import AboutAI from "./components/AboutAI";
import AdminDashboard from "./components/AdminDashboard";
import Login from "./components/Login";
import ProtectedRoute from "./components/ProtectedRoute"; // ✅ Add this import

function App() {
  return (
    <div className="min-h-screen bg-background">
      <Navigation />
      <main>
        <Routes>
          {/*Public Routes */}
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<AboutAI />} />
          <Route path="/login" element={<Login />} />

          {/*Protected Routes */}
          <Route
            path="/screening"
            element={
              <ProtectedRoute allowedRoles={["user", "admin"]}>
                <Screening />
              </ProtectedRoute>
            }
          />

          <Route
            path="/admin"
            element={
              <ProtectedRoute allowedRoles={["admin"]}>
                <AdminDashboard />
              </ProtectedRoute>
            }
          />

          {/*Catch-All Redirect */}
          <Route path="*" element={<Navigate to="/" />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
