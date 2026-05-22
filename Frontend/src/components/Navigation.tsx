// src/components/Navigation.tsx
import React from "react";
import { useNavigate, useLocation } from "react-router-dom";
import { Stethoscope, Home, Mic, Brain, Settings, LogOut, LogIn } from "lucide-react";
import { Button } from "./ui/button";

const Navigation: React.FC = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const currentPath = location.pathname;

  const token = localStorage.getItem("token");
  const role = localStorage.getItem("role");

  const handleLogout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("role");
    navigate("/login");
  };

  // ✅ Role-based navigation items
  const navItems = [
    { path: "/", label: "Home", icon: Home },
    ...(role === "user" || role === "admin"
      ? [{ path: "/screening", label: "Screening", icon: Mic }]
      : []),
    { path: "/about", label: "About AI", icon: Brain },
    ...(role === "admin" ? [{ path: "/admin", label: "Admin", icon: Settings }] : []),
  ];

  return (
    <nav className="bg-white shadow-sm border-b">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16 items-center">
          {/* Left: Logo */}
          <div className="flex items-center">
            <Stethoscope className="h-8 w-8 text-primary" />
            <span className="ml-2 text-xl font-bold text-gray-900">AyuVaani</span>
            {role && (
              <span className="ml-3 text-sm text-gray-500 italic">
                ({role})
              </span>
            )}
          </div>

          {/* Right: Navigation buttons */}
          <div className="flex items-center space-x-3">
            {navItems.map(({ path, label, icon: Icon }) => (
              <Button
                key={path}
                variant={currentPath === path ? "default" : "ghost"}
                onClick={() => navigate(path)}
                className="flex items-center space-x-2"
              >
                <Icon className="h-4 w-4" />
                <span>{label}</span>
              </Button>
            ))}

            {/* ✅ Dynamic Login / Logout button */}
            {token ? (
              <Button
                onClick={handleLogout}
                variant="destructive"
                className="flex items-center space-x-2"
              >
                <LogOut className="h-4 w-4" />
                <span>Logout</span>
              </Button>
            ) : (
              <Button
                onClick={() => navigate("/login")}
                variant="default"
                className="flex items-center space-x-2"
              >
                <LogIn className="h-4 w-4" />
                <span>Login</span>
              </Button>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navigation;
