// src/components/Home.tsx
import React from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "./ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "./ui/card";
import { Badge } from "./ui/badge";
import { Alert, AlertDescription } from "./ui/alert";
import {
  Brain,
  Zap,
  Shield,
  Mic,
  CheckCircle,
  AlertTriangle,
} from "lucide-react";
import ImageWithFallback from "./figma/ImageWithFallback";

const Home: React.FC = () => {
  const navigate = useNavigate();

  const features = [
    {
      icon: Zap,
      title: "Instant Analysis",
      description:
        "Get results in seconds with our advanced AI-powered voice analysis technology.",
    },
    {
      icon: Shield,
      title: "Privacy First",
      description:
        "Your audio data is processed locally and never stored permanently.",
    },
    {
      icon: Brain,
      title: "AI-Powered",
      description:
        "Advanced machine learning models trained on thousands of voice samples.",
    },
  ];

  const steps = [
    {
      number: "01",
      title: "Upload or Record",
      description:
        "Upload an audio file or record your voice directly in the browser.",
    },
    {
      number: "02",
      title: "AI Analysis",
      description:
        "Our AI analyzes acoustic features to detect potential COVID-19 symptoms.",
    },
    {
      number: "03",
      title: "Get Results",
      description:
        "Receive instant results with confidence scores and recommendations.",
    },
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* ================= HERO SECTION ================= */}
      <section className="relative py-20 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            {/* Left Section */}
            <div className="space-y-8">
              <div className="space-y-4">
                <Badge variant="secondary" className="w-fit">
                  <Brain className="h-4 w-4 mr-2" />
                  AI-Powered Screening
                </Badge>

                <h1 className="text-4xl lg:text-6xl font-bold text-gray-900 leading-tight">
                  Acoustic COVID{" "}
                  <span className="text-primary">Screening</span>
                </h1>

                <p className="text-xl text-gray-600 leading-relaxed">
                  Advanced AI-powered voice analysis for COVID-19 screening.
                  Get instant, accurate results with our cutting-edge machine
                  learning technology.
                </p>
              </div>

              <div className="flex flex-col sm:flex-row gap-4">
                <Button
                  size="lg"
                  onClick={() => navigate("/screening")}
                  className="text-lg px-8 py-6"
                >
                  <Mic className="h-5 w-5 mr-2" />
                  Start Screening
                </Button>

                <Button
                  variant="outline"
                  size="lg"
                  onClick={() => navigate("/about")}
                  className="text-lg px-8 py-6"
                >
                  <Brain className="h-5 w-5 mr-2" />
                  Learn About AI
                </Button>
              </div>
            </div>

            {/* Right Section */}
            <div className="relative">
              <div className="bg-white rounded-2xl shadow-2xl p-8">
                <ImageWithFallback
                  src="/covid_hero_image.jpg"
                  alt="COVID Screening Interface"
                  className="w-full h-64 object-cover rounded-lg"
                  fallbackClassName="w-full h-64 rounded-lg"
                />

                <div className="mt-6 space-y-4">
                  <div className="flex items-center space-x-3">
                    <div className="w-3 h-3 bg-green-500 rounded-full"></div>
                    <span className="text-sm text-gray-600">
                      Analysis Complete
                    </span>
                  </div>

                  <div className="bg-green-50 p-4 rounded-lg">
                    <div className="flex items-center space-x-2">
                      <CheckCircle className="h-5 w-5 text-green-600" />
                      <span className="font-medium text-green-800">
                        Healthy Voice Pattern
                      </span>
                    </div>
                    <p className="text-sm text-green-600 mt-1">
                      Confidence: 87%
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ================= FEATURES SECTION ================= */}
      <section className="py-20 px-4 sm:px-6 lg:px-8 bg-white">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-3xl lg:text-4xl font-bold text-gray-900 mb-4">
              Why Choose Our System?
            </h2>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Our advanced AI technology provides accurate, fast, and secure
              COVID-19 voice screening.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {features.map((feature, index) => {
              const Icon = feature.icon;
              return (
                <Card
                  key={index}
                  className="text-center p-8 hover:shadow-lg transition-shadow"
                >
                  <CardHeader>
                    <div className="w-16 h-16 bg-primary/10 rounded-full flex items-center justify-center mx-auto mb-4">
                      <Icon className="h-8 w-8 text-primary" />
                    </div>
                    <CardTitle className="text-xl">{feature.title}</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <CardDescription className="text-base">
                      {feature.description}
                    </CardDescription>
                  </CardContent>
                </Card>
              );
            })}
          </div>
        </div>
      </section>

      {/* ================= HOW IT WORKS ================= */}
      <section className="py-20 px-4 sm:px-6 lg:px-8 bg-gray-50">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-3xl lg:text-4xl font-bold text-gray-900 mb-4">
              How It Works
            </h2>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Simple, fast, and accurate COVID-19 voice screening in three easy
              steps.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {steps.map((step, index) => (
              <div key={index} className="text-center">
                <div className="relative mb-8">
                  <div className="w-20 h-20 bg-primary text-white rounded-full flex items-center justify-center mx-auto text-2xl font-bold">
                    {step.number}
                  </div>
                  {index < steps.length - 1 && (
                    <div className="hidden md:block absolute top-10 left-1/2 w-full h-0.5 bg-gray-300 transform translate-x-10"></div>
                  )}
                </div>
                <h3 className="text-xl font-semibold text-gray-900 mb-4">
                  {step.title}
                </h3>
                <p className="text-gray-600">{step.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ================= STATS SECTION ================= */}
      <section className="py-20 px-4 sm:px-6 lg:px-8 bg-primary text-white">
        <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-4 gap-8 text-center">
          <div>
            <div className="text-4xl font-bold mb-2">90%</div>
            <div className="text-primary-foreground/80">Accuracy Rate</div>
          </div>
          <div>
            <div className="text-4xl font-bold mb-2">5s</div>
            <div className="text-primary-foreground/80">
              Average Analysis Time
            </div>
          </div>
          <div>
            <div className="text-4xl font-bold mb-2">1K+</div>
            <div className="text-primary-foreground/80">
              Voice Samples Analyzed
            </div>
          </div>
          <div>
            <div className="text-4xl font-bold mb-2">24/7</div>
            <div className="text-primary-foreground/80">Available</div>
          </div>
        </div>
      </section>

      {/* ================= DISCLAIMER SECTION ================= */}
      <section className="py-12 px-4 sm:px-6 lg:px-8 bg-yellow-50">
        <div className="max-w-4xl mx-auto">
          <Alert>
            <AlertTriangle className="h-4 w-4" />
            <AlertDescription>
              <strong>Important Disclaimer:</strong> This system is for research
              and educational purposes only. It should not be used as a
              substitute for professional medical diagnosis or treatment.
            </AlertDescription>
          </Alert>
        </div>
      </section>
    </div>
  );
};

export default Home;
