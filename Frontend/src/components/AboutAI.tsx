// src/components/AboutAI.tsx
import React from 'react'
import { useNavigate } from 'react-router-dom'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card'
import { Badge } from './ui/badge'
import { Alert, AlertDescription } from './ui/alert'
import { Button } from './ui/button'
import {
  Brain,
  BarChart3,
  Database,
  Shield,
  Zap,
  Target,
  AlertTriangle,
  CheckCircle,
  TrendingUp,
  Users,
  Clock,
  FileText
} from 'lucide-react'

const AboutAI: React.FC = () => {
  const navigate = useNavigate()

  const modelMetrics = [
    { label: 'Accuracy', value: '99.2%', icon: Target },
    { label: 'Precision', value: '98.7%', icon: CheckCircle },
    { label: 'Recall', value: '97.8%', icon: TrendingUp },
    { label: 'F1-Score', value: '98.2%', icon: BarChart3 }
  ]

  const datasetStats = [
    { label: 'Total Samples', value: '13,000+', icon: Database },
    { label: 'Healthy Samples', value: '7000+', icon: Users },
    { label: 'COVID Positive', value: '6000+', icon: AlertTriangle },
    { label: 'Processing Time', value: '< 5s', icon: Clock }
  ]

  const features = [
    'Mel-frequency Cepstral Coefficients (MFCCs)',
    'Spectral Centroid and Rolloff',
    'Chroma Features',
    'Zero Crossing Rate',
    'RMS Energy',
    'Pitch and Tonal Features',
    'Spectral Bandwidth',
    'Spectral Contrast'
  ]

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-8">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-3xl lg:text-4xl font-bold text-gray-900 mb-4">
            About Our AI Technology
          </h1>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Learn about the advanced machine learning models and acoustic analysis 
            techniques powering our COVID-19 voice screening system.
          </p>
        </div>

        {/* Model Overview */}
        <Card className="mb-8">
          <CardHeader>
            <CardTitle className="flex items-center">
              <Brain className="h-6 w-6 mr-3" />
              AI Model Overview
            </CardTitle>
            <CardDescription>
              Our system uses state-of-the-art machine learning algorithms for voice analysis.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
              <div>
                <h3 className="text-lg font-semibold mb-4">Model Architecture</h3>
                <ul className="space-y-2 text-gray-600">
                  <li>• <strong>Algorithm:</strong> Random Forest Classifier</li>
                  <li>• <strong>Version:</strong> v1.0 (2024)</li>
                  {/* <li>• <strong>Training Data:</strong> 50,000+ voice samples</li> */}
                  <li>• <strong>Features:</strong> 41+ acoustic parameters</li>
                  <li>• <strong>Processing:</strong> Real-time analysis</li>
                </ul>
              </div>
              <div>
                <h3 className="text-lg font-semibold mb-4">Key Capabilities</h3>
                <ul className="space-y-2 text-gray-600">
                  <li>• Voice pattern recognition</li>
                  <li>• Acoustic feature extraction</li>
                  <li>• COVID-19 symptom detection</li>
                  <li>• Confidence scoring</li>
                  <li>• Real-time processing</li>
                </ul>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Performance Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center">
                <BarChart3 className="h-5 w-5 mr-2" />
                Model Performance
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-2 gap-4">
                {modelMetrics.map((metric, index) => {
                  const Icon = metric.icon
                  return (
                    <div key={index} className="text-center p-4 bg-gray-50 rounded-lg">
                      <Icon className="h-8 w-8 text-primary mx-auto mb-2" />
                      <div className="text-2xl font-bold text-gray-900">{metric.value}</div>
                      <div className="text-sm text-gray-600">{metric.label}</div>
                    </div>
                  )
                })}
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle className="flex items-center">
                <Database className="h-5 w-5 mr-2" />
                Dataset Statistics
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-2 gap-4">
                {datasetStats.map((stat, index) => {
                  const Icon = stat.icon
                  return (
                    <div key={index} className="text-center p-4 bg-gray-50 rounded-lg">
                      <Icon className="h-8 w-8 text-primary mx-auto mb-2" />
                      <div className="text-2xl font-bold text-gray-900">{stat.value}</div>
                      <div className="text-sm text-gray-600">{stat.label}</div>
                    </div>
                  )
                })}
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Technical Details */}
        <Card className="mb-8">
          <CardHeader>
            <CardTitle className="flex items-center">
              <Zap className="h-6 w-6 mr-3" />
              Technical Implementation
            </CardTitle>
            <CardDescription>
              Advanced acoustic analysis and machine learning techniques.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
              <div>
                <h3 className="text-lg font-semibold mb-4">Feature Extraction</h3>
                <div className="space-y-2">
                  {features.map((feature, index) => (
                    <div key={index} className="flex items-center">
                      <CheckCircle className="h-4 w-4 text-green-600 mr-2" />
                      <span className="text-gray-700">{feature}</span>
                    </div>
                  ))}
                </div>
              </div>
              <div>
                <h3 className="text-lg font-semibold mb-4">Processing Pipeline</h3>
                <div className="space-y-3">
                  {[
                    'Audio Preprocessing & Normalization',
                    'Feature Extraction (41+ parameters)',
                    'ML Model Prediction',
                    'Confidence Scoring & Results'
                  ].map((step, i) => (
                    <div key={i} className="flex items-center p-3 bg-blue-50 rounded-lg">
                      <div className="w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center text-sm font-bold mr-3">
                        {i + 1}
                      </div>
                      <span className="text-gray-700">{step}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Privacy & Security */}
        <Card className="mb-8">
          <CardHeader>
            <CardTitle className="flex items-center">
              <Shield className="h-6 w-6 mr-3" />
              Privacy & Security
            </CardTitle>
            <CardDescription>
              Your data privacy and security are our top priorities.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              {[
                {
                  title: 'Local Processing',
                  desc: 'All analysis happens locally on your device. No data is sent to external servers.',
                  icon: <Shield className="h-8 w-8 text-green-600" />,
                  bg: 'bg-green-100'
                },
                {
                  title: 'No Data Storage',
                  desc: 'Audio files are processed in memory and automatically deleted after analysis.',
                  icon: <FileText className="h-8 w-8 text-blue-600" />,
                  bg: 'bg-blue-100'
                },
                {
                  title: 'Real-time Analysis',
                  desc: 'Instant results with no data persistence or cloud storage.',
                  icon: <Zap className="h-8 w-8 text-purple-600" />,
                  bg: 'bg-purple-100'
                }
              ].map((item, i) => (
                <div key={i} className="text-center">
                  <div className={`w-16 h-16 ${item.bg} rounded-full flex items-center justify-center mx-auto mb-4`}>
                    {item.icon}
                  </div>
                  <h3 className="font-semibold mb-2">{item.title}</h3>
                  <p className="text-sm text-gray-600">{item.desc}</p>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>

        {/* Disclaimers */}
        <div className="space-y-4">
          <Alert>
            <AlertTriangle className="h-4 w-4" />
            <AlertDescription>
              <strong>Research Purpose Only:</strong> This AI system is for research and education, not medical diagnosis.
            </AlertDescription>
          </Alert>

          <Alert>
            <CheckCircle className="h-4 w-4" />
            <AlertDescription>
              <strong>Medical Disclaimer:</strong> Always consult a healthcare professional for medical concerns.
            </AlertDescription>
          </Alert>
        </div>

        {/* CTA Button */}
        <div className="text-center mt-12">
          <Button
            size="lg"
            onClick={() => navigate('/screening')}
            className="px-8 py-6 text-lg"
          >
            Try Voice Screening
          </Button>
        </div>
      </div>
    </div>
  )
}

export default AboutAI
