import React, { useState, useRef, useCallback } from "react";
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
import { Progress } from "./ui/progress";
import { Alert, AlertDescription } from "./ui/alert";
import {
  Upload,
  Mic,
  Square,
  FileAudio,
  CheckCircle,
  AlertTriangle,
  Loader2,
  Trash2,
  Play,
} from "lucide-react";
import api from "@/api/axiosClient";

type AnalysisResult = {
  prediction: "healthy" | "covid_positive";
  confidence: number;
  timestamp: string;
};

const Screening: React.FC = () => {
  const navigate = useNavigate();
  const [isRecording, setIsRecording] = useState(false);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [uploadedFile, setUploadedFile] = useState<File | null>(null);
  const [audioUrl, setAudioUrl] = useState<string | null>(null);
  const [analysisResult, setAnalysisResult] = useState<AnalysisResult | null>(
    null
  );
  const [analysisProgress, setAnalysisProgress] = useState(0);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const mediaRecorderRef = useRef<MediaRecorder | null>(null);
  const audioChunksRef = useRef<Blob[]>([]);

  // 🔹 Upload Audio File to Backend
  const uploadToBackend = async (file: File): Promise<string | null> => {
    try {
      const formData = new FormData();
      formData.append("file", file);
      formData.append("user_id", "frontend_user");

      const response = await api.post("/api/screening/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      return response.data.file_id;
    } catch (error) {
      console.error("Error uploading file:", error);
      alert("Failed to upload file. Please try again.");
      return null;
    }
  };

  // 🔹 Analyze Uploaded File
  const analyzeFile = async (fileId: string) => {
    try {
      setIsAnalyzing(true);
      setAnalysisProgress(0);

      const progressInterval = setInterval(() => {
        setAnalysisProgress((prev) =>
          prev < 95 ? prev + Math.random() * 10 : prev
        );
      }, 300);

      const formData = new FormData();
      formData.append("user_id", "frontend_user");

      const response = await api.post(
        `/api/screening/analyze/${fileId}`,
        formData
      );

      clearInterval(progressInterval);
      setAnalysisProgress(100);

      const result = response.data.analysis_result;
      setAnalysisResult({
        prediction: result.prediction,
        confidence: result.confidence,
        timestamp: new Date().toISOString(),
      });
    } catch (error) {
      console.error("Error analyzing file:", error);
      alert("Error analyzing file. Please try again.");
    } finally {
      setIsAnalyzing(false);
    }
  };

  // 🔹 Handle File Upload
  const handleFileUpload = useCallback((file: File) => {
    if (file.type.startsWith("audio/")) {
      setUploadedFile(file);
      setAudioUrl(URL.createObjectURL(file));
      setAnalysisResult(null);
    } else {
      alert("Please upload a valid audio file (WAV/MP3).");
    }
  }, []);

  const handleFileInput = useCallback(
    (e: React.ChangeEvent<HTMLInputElement>) => {
      if (e.target.files && e.target.files[0])
        handleFileUpload(e.target.files[0]);
    },
    [handleFileUpload]
  );

  // 🔹 Start Recording
  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const mediaRecorder = new MediaRecorder(stream);
      mediaRecorderRef.current = mediaRecorder;
      audioChunksRef.current = [];

      mediaRecorder.ondataavailable = (event) =>
        audioChunksRef.current.push(event.data);
      mediaRecorder.onstop = () => {
        const audioBlob = new Blob(audioChunksRef.current, {
          type: "audio/wav",
        });
        const audioFile = new File([audioBlob], "recording.wav", {
          type: "audio/wav",
        });
        setUploadedFile(audioFile);
        setAudioUrl(URL.createObjectURL(audioBlob));
      };

      mediaRecorder.start();
      setIsRecording(true);
    } catch {
      alert("Please allow microphone access.");
    }
  };

  // 🔹 Stop Recording
  const stopRecording = () => {
    mediaRecorderRef.current?.stop();
    setIsRecording(false);
  };

  // 🔹 Analyze Button Handler
  const handleAnalyze = async () => {
    if (!uploadedFile) return alert("No audio file to analyze!");
    const fileId = await uploadToBackend(uploadedFile);
    if (fileId) await analyzeFile(fileId);
  };

  // 🔹 Clear Audio
  const clearAudio = () => {
    setUploadedFile(null);
    setAudioUrl(null);
    setAnalysisResult(null);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-8">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="text-3xl font-bold text-center mb-8">
          COVID-19 Voice Screening
        </h1>

        {/* Upload Section */}
        <Card className="mb-6">
          <CardHeader>
            <CardTitle>Upload or Record Audio</CardTitle>
            <CardDescription>
              Upload an audio file or record your voice.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <input
              type="file"
              accept="audio/*"
              ref={fileInputRef}
              onChange={handleFileInput}
              className="hidden"
            />
            <div className="flex justify-center gap-4">
              <Button onClick={() => fileInputRef.current?.click()}>
                <Upload className="h-4 w-4 mr-2" />
                Choose File
              </Button>
              {!isRecording ? (
                <Button onClick={startRecording}>
                  <Mic className="h-4 w-4 mr-2" /> Record
                </Button>
              ) : (
                <Button variant="destructive" onClick={stopRecording}>
                  <Square className="h-4 w-4 mr-2" /> Stop
                </Button>
              )}
            </div>
          </CardContent>
        </Card>

        {/* Preview Section */}
        {audioUrl && (
          <Card className="mb-6">
            <CardHeader>
              <CardTitle>Preview</CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              <audio controls src={audioUrl} className="w-full" />
              <div className="flex justify-center gap-4">
                <Button onClick={handleAnalyze} disabled={isAnalyzing}>
                  {isAnalyzing ? (
                    <>
                      <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                      Analyzing...
                    </>
                  ) : (
                    <>
                      <Play className="h-4 w-4 mr-2" /> Analyze Voice
                    </>
                  )}
                </Button>
                <Button variant="outline" onClick={clearAudio}>
                  <Trash2 className="h-4 w-4 mr-2" /> Clear
                </Button>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Progress Section */}
        {isAnalyzing && (
          <Card className="mb-6">
            <CardHeader>
              <CardTitle>Processing...</CardTitle>
            </CardHeader>
            <CardContent>
              <Progress value={analysisProgress} />
            </CardContent>
          </Card>
        )}

        {/* Analysis Result */}
        {analysisResult && (
          <Card
            className={`border-2 ${
              analysisResult.prediction === "healthy"
                ? "border-green-500 bg-green-50"
                : "border-red-500 bg-red-50"
            }`}
          >
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                {analysisResult.prediction === "healthy" ? (
                  <CheckCircle className="text-green-600" />
                ) : (
                  <AlertTriangle className="text-red-600" />
                )}
                Analysis Result
              </CardTitle>
            </CardHeader>

            <CardContent className="space-y-4">
              {/* Primary Result */}
              <div className="text-center">
                <p className="text-lg font-semibold">
                  {analysisResult.prediction === "healthy"
                    ? "Healthy Voice Pattern"
                    : "Possible COVID-19 Symptoms Detected"}
                </p>
                <Badge
                  variant={
                    analysisResult.prediction === "healthy"
                      ? "secondary"
                      : "destructive"
                  }
                  className="mt-2 text-lg px-3 py-1"
                >
                  Confidence: {analysisResult.confidence}%
                </Badge>
              </div>

              {/* Audio Sample Info */}
              {uploadedFile && (
                <div className="mt-6 border-t pt-4 text-sm text-gray-700 space-y-1">
                  <h3 className="font-semibold mb-1 text-gray-900 flex items-center gap-2">
                    <FileAudio className="h-4 w-4 text-primary" /> Sample Details
                  </h3>
                  <p>
                    <strong>File Name:</strong> {uploadedFile.name}
                  </p>
                  <p>
                    <strong>File Type:</strong> {uploadedFile.type || "Unknown"}
                  </p>
                  <p>
                    <strong>File Size:</strong>{" "}
                    {(uploadedFile.size / 1024 / 1024).toFixed(2)} MB
                  </p>
                  <p>
                    <strong>Analyzed On:</strong>{" "}
                    {new Date(analysisResult.timestamp).toLocaleString()}
                  </p>
                </div>
              )}
            </CardContent>
          </Card>
        )}

        {/* Disclaimer */}
        <Alert className="mt-8">
          <AlertTriangle className="h-4 w-4" />
          <AlertDescription>
            This screening system is for educational and research purposes only.
            It does not provide a medical diagnosis.
          </AlertDescription>
        </Alert>
      </div>
    </div>
  );
};

export default Screening;
