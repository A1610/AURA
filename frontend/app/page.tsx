"use client";

import { useState, useEffect } from "react";

interface Tool {
  name: string;
  description: string;
}

export default function Home() {
  const [task, setTask] = useState("");
  const [response, setResponse] = useState("Agent output will appear here...");
  const [loading, setLoading] = useState(false);
  const [tools, setTools] = useState<Tool[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchTools();
  }, []);

  const fetchTools = async () => {
    try {
      const res = await fetch("http://127.0.0.1:8000/tools");
      if (!res.ok) throw new Error("Failed to fetch tools");
      const data = await res.json();
      setTools(data.tools || []);
    } catch (err) {
      console.error("Failed to fetch tools:", err);
      setError("Failed to load tools. Make sure backend is running on port 8000.");
    }
  };

  const runTask = async () => {
    if (!task.trim()) return;

    setLoading(true);
    setResponse("Running agent...");
    setError(null);

    try {
      const res = await fetch("http://127.0.0.1:8000/task", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ prompt: task }),
      });

      if (!res.ok) throw new Error(`HTTP ${res.status}`);

      const data = await res.json();
      setResponse(data.content || "No response from agent");
    } catch (err) {
      console.error("Task execution failed:", err);
      setResponse("❌ Error: Failed to execute task");
      setError("Connection failed. Please check if backend is running.");
    } finally {
      setLoading(false);
    }
  };

  const clearResponse = () => {
    setResponse("Agent output will appear here...");
    setError(null);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-gray-950 text-gray-100">
      {/* Header */}
      <header className="border-b border-gray-800/50 backdrop-blur-sm bg-gray-950/80 px-6 py-4">
        <div className="flex items-center justify-between">
          <h1 className="text-xl font-semibold tracking-wide bg-gradient-to-r from-indigo-400 to-purple-400 bg-clip-text text-transparent">
            AURA • MCP Command Center
          </h1>
          <div className="flex items-center gap-2 text-xs text-gray-400">
            <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
            Backend Connected
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div className="flex flex-1 min-h-[calc(100vh-80px)]">
        {/* Tools Panel */}
        <aside className="w-72 border-r border-gray-800/50 p-6 bg-gray-950/50">
          <div className="flex items-center gap-2 mb-4">
            <div className="w-2 h-2 bg-indigo-500 rounded-full"></div>
            <h2 className="text-sm font-medium text-gray-300">Available Tools</h2>
          </div>

          <div className="space-y-3">
            {error ? (
              <div className="bg-red-900/20 border border-red-800/50 rounded-lg p-4 text-sm text-red-400">
                {error}
              </div>
            ) : tools.length > 0 ? (
              tools.map((tool, index) => (
                <div
                  key={index}
                  className="bg-gray-800/50 hover:bg-gray-800/70 border border-gray-700/50 rounded-lg p-4 transition-all duration-200 hover:border-indigo-500/30"
                >
                  <div className="font-medium text-indigo-300 mb-1">{tool.name}</div>
                  <div className="text-gray-400 text-xs leading-relaxed">{tool.description}</div>
                </div>
              ))
            ) : (
              <div className="bg-gray-800/30 rounded-lg p-4 text-sm text-gray-500 animate-pulse">
                Loading tools...
              </div>
            )}
          </div>
        </aside>

        {/* Main Panel */}
        <div className="flex-1 p-6 flex flex-col gap-6">
          {/* Task Input */}
          <div className="bg-gray-800/30 border border-gray-700/50 rounded-xl p-6 backdrop-blur-sm">
            <h3 className="text-lg font-medium mb-4 text-gray-200">Task Input</h3>
            <textarea
              value={task}
              onChange={(e) => setTask(e.target.value)}
              placeholder="Describe what you want the agent to do..."
              className="w-full h-32 bg-gray-900/50 border border-gray-600/50 rounded-lg p-4 text-sm resize-none focus:outline-none focus:ring-2 focus:ring-indigo-500/50 focus:border-indigo-500/50 transition-all duration-200 placeholder-gray-500"
            />
            <div className="flex gap-3 mt-4">
              <button
                onClick={runTask}
                disabled={loading || !task.trim()}
                className="px-6 py-2 bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 rounded-lg text-sm font-medium flex items-center gap-2"
              >
                {loading ? (
                  <>
                    <div className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin"></div>
                    Running...
                  </>
                ) : (
                  <>
                    <span>🚀</span>
                    Run Task
                  </>
                )}
              </button>
              <button
                onClick={() => setTask("")}
                className="px-4 py-2 bg-gray-700 hover:bg-gray-600 transition-colors duration-200 rounded-lg text-sm font-medium"
              >
                Clear
              </button>
            </div>
          </div>

          {/* Response Panel */}
          <div className="flex-1 bg-gray-800/30 border border-gray-700/50 rounded-xl p-6 backdrop-blur-sm">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-lg font-medium text-gray-200">Agent Response</h3>
              <button
                onClick={clearResponse}
                className="text-xs text-gray-400 hover:text-gray-300 transition-colors duration-200"
              >
                Clear Output
              </button>
            </div>
            <div className="bg-gray-900/50 border border-gray-600/30 rounded-lg p-4 h-full overflow-auto">
              <pre className="text-sm text-gray-300 whitespace-pre-wrap font-mono leading-relaxed">
                {response}
              </pre>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
