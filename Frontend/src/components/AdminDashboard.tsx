import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { 
  Card, CardContent, CardDescription, CardHeader, CardTitle 
} from "./ui/card";
import { Button } from "./ui/button";
import { Badge } from "./ui/badge";
import { Tabs, TabsList, TabsTrigger, TabsContent } from "./ui/tabs";
import { Alert, AlertDescription } from "./ui/alert";
import {
  FileAudio,
  Activity,
  Database,
  Settings,
  Brain,
  Loader2,
  AlertTriangle,
  CheckCircle,
  Trash2,
} from "lucide-react";
import api from "@/api/axiosClient";

interface SystemStats {
  total_files: number;
  processed_files: number;
  pending_files: number;
  healthy_count: number;
  covid_positive_count: number;
  average_confidence: number;
  recent_uploads_24h: number;
  recent_analyses_24h: number;
  system_uptime: string;
  last_model_update: string;
}

interface FileRecord {
  id: string;
  filename: string;
  file_size: number;
  file_type: string;
  upload_time: string;
  analysis_result?: string;
  confidence?: number;
  is_processed?: boolean;
}

interface LogEntry {
  id: string;
  level: string;
  message: string;
  source: string;
  timestamp: string;
}

const AdminDashboard: React.FC = () => {
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState("overview");
  const [stats, setStats] = useState<SystemStats | null>(null);
  const [files, setFiles] = useState<FileRecord[]>([]);
  const [logs, setLogs] = useState<LogEntry[]>([]);
  const [loading, setLoading] = useState(false);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      const [statsRes, filesRes, logsRes] = await Promise.all([
        api.get("/api/admin/stats"),
        api.get("/api/admin/files"),
        api.get("/api/admin/logs"),
      ]);
      setStats(statsRes.data);
      setFiles(filesRes.data.files || []);
      setLogs(logsRes.data.logs || []);
    } catch (error) {
      console.error("Error loading admin dashboard:", error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const handleDeleteFile = async (fileId: string) => {
    try {
      await api.delete(`/api/admin/files/${fileId}`);
      setFiles(files.filter((f) => f.id !== fileId));
    } catch (error) {
      console.error("Error deleting file:", error);
      alert("Failed to delete file.");
    }
  };

  const getLogColor = (level: string) => {
    switch (level) {
      case "error":
        return "bg-red-50 border-red-200";
      case "warning":
        return "bg-yellow-50 border-yellow-200";
      default:
        return "bg-green-50 border-green-200";
    }
  };

  if (loading)
    return (
      <div className="flex items-center justify-center min-h-screen bg-gray-50">
        <Loader2 className="h-10 w-10 animate-spin text-primary" />
      </div>
    );

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="text-3xl lg:text-4xl font-bold text-gray-900 mb-4">
          Admin Dashboard
        </h1>
        <p className="text-gray-600 mb-8">
          Monitor system performance and activity logs.
        </p>

        <Tabs value={activeTab} onValueChange={setActiveTab}>
          <TabsList className="grid grid-cols-4">
            <TabsTrigger value="overview">Overview</TabsTrigger>
            <TabsTrigger value="files">Files</TabsTrigger>
            <TabsTrigger value="logs">Logs</TabsTrigger>
            <TabsTrigger value="model">Model</TabsTrigger>
          </TabsList>

          {/* Overview */}
          <TabsContent value="overview" className="space-y-6 mt-6">
            {stats ? (
              <>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                  <Card>
                    <CardHeader className="flex justify-between items-center">
                      <CardTitle>Total Files</CardTitle>
                      <Database className="h-4 w-4 text-muted-foreground" />
                    </CardHeader>
                    <CardContent>
                      <div className="text-3xl font-bold">
                        {stats.total_files}
                      </div>
                    </CardContent>
                  </Card>

                  <Card>
                    <CardHeader className="flex justify-between items-center">
                      <CardTitle>Healthy</CardTitle>
                      <CheckCircle className="h-4 w-4 text-green-500" />
                    </CardHeader>
                    <CardContent>
                      <div className="text-3xl font-bold text-green-600">
                        {stats.healthy_count}
                      </div>
                    </CardContent>
                  </Card>

                  <Card>
                    <CardHeader className="flex justify-between items-center">
                      <CardTitle>COVID Positive</CardTitle>
                      <AlertTriangle className="h-4 w-4 text-red-500" />
                    </CardHeader>
                    <CardContent>
                      <div className="text-3xl font-bold text-red-600">
                        {stats.covid_positive_count}
                      </div>
                    </CardContent>
                  </Card>

                  <Card>
                    <CardHeader className="flex justify-between items-center">
                      <CardTitle>Avg Confidence</CardTitle>
                      <Activity className="h-4 w-4 text-blue-500" />
                    </CardHeader>
                    <CardContent>
                      <div className="text-3xl font-bold">
                        {stats.average_confidence.toFixed(2)}%
                      </div>
                    </CardContent>
                  </Card>
                </div>

                <Card>
                  <CardHeader>
                    <CardTitle>System Information</CardTitle>
                  </CardHeader>
                  <CardContent className="space-y-2">
                    <p>Uptime: {stats.system_uptime}</p>
                    <p>Last Model Update: {stats.last_model_update}</p>
                    <p>Recent Uploads (24h): {stats.recent_uploads_24h}</p>
                    <p>Recent Analyses (24h): {stats.recent_analyses_24h}</p>
                  </CardContent>
                </Card>
              </>
            ) : (
              <p className="text-center text-gray-500">No data available.</p>
            )}
          </TabsContent>

          {/* Files */}
          <TabsContent value="files" className="mt-6">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center">
                  <FileAudio className="h-5 w-5 mr-2" /> Uploaded Files
                </CardTitle>
              </CardHeader>
              <CardContent>
                {files.length === 0 ? (
                  <p className="text-center text-gray-500">
                    No uploaded files found.
                  </p>
                ) : (
                  <div className="space-y-4">
                    {files.map((file) => (
                      <div
                        key={file.id}
                        className="flex justify-between items-center border p-4 rounded-lg"
                      >
                        <div>
                          <p className="font-semibold">{file.filename}</p>
                          <p className="text-sm text-gray-600">
                            {new Date(file.upload_time).toLocaleString()} •{" "}
                            {file.file_type.toUpperCase()}
                          </p>
                        </div>
                        <div className="flex items-center space-x-3">
                          <Badge
                            variant={
                              file.analysis_result === "healthy"
                                ? "secondary"
                                : "destructive"
                            }
                          >
                            {file.analysis_result || "Pending"}
                          </Badge>
                          <Button
                            size="sm"
                            variant="outline"
                            onClick={() => handleDeleteFile(file.id)}
                          >
                            <Trash2 className="h-4 w-4" />
                          </Button>
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </CardContent>
            </Card>
          </TabsContent>

          {/* Logs */}
          <TabsContent value="logs" className="mt-6">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center">
                  <Activity className="h-5 w-5 mr-2" /> System Logs
                </CardTitle>
              </CardHeader>
              <CardContent>
                {logs.length === 0 ? (
                  <p className="text-center text-gray-500">No logs available.</p>
                ) : (
                  <div className="space-y-3">
                    {logs.map((log) => (
                      <div
                        key={log.id}
                        className={`p-4 border rounded-lg ${getLogColor(
                          log.level
                        )}`}
                      >
                        <div className="flex justify-between items-center">
                          <p className="font-semibold">{log.message}</p>
                          <span className="text-xs text-gray-500">
                            {new Date(log.timestamp).toLocaleString()}
                          </span>
                        </div>
                        <p className="text-xs text-gray-600">
                          Source: {log.source}
                        </p>
                      </div>
                    ))}
                  </div>
                )}
              </CardContent>
            </Card>
          </TabsContent>

          {/* Model */}
          <TabsContent value="model" className="mt-6">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center">
                  <Brain className="h-5 w-5 mr-2" /> Model Management
                </CardTitle>
              </CardHeader>
              <CardContent>
                <Button variant="outline" className="w-full">
                  <Settings className="h-4 w-4 mr-2" /> Model Settings
                </Button>
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>

        <Alert className="mt-10">
          <AlertTriangle className="h-4 w-4" />
          <AlertDescription>
            This dashboard is for research and system monitoring only.
          </AlertDescription>
        </Alert>
      </div>
    </div>
  );
};

export default AdminDashboard;
