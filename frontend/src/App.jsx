import React, { useState, useEffect, useRef } from "react";
import useWebSocket, { ReadyState } from "react-use-websocket";
import {
  Send,
  User as UserIcon,
  Bot as BotIcon,
  Mic,
  Square,
  Sparkles,
  Moon,
  Sun,
  Settings,
  Volume2,
  X,
  Trash2,
} from "lucide-react";

const SpeechRecognition =
  window.SpeechRecognition || window.webkitSpeechRecognition;

function App() {
  const [socketUrl] = useState("ws://localhost:8000/ws");
  const [history, setHistory] = useState([]);
  const [status, setStatus] = useState("Connecting...");
  const [isListening, setIsListening] = useState(false);
  const [isSpeaking, setIsSpeaking] = useState(false);
  const [inputText, setInputText] = useState("");
  const [isDarkMode, setIsDarkMode] = useState(true);
  const [hasWelcomed, setHasWelcomed] = useState(false);
  const [volume, setVolume] = useState(1.0);
  const [isSettingsOpen, setIsSettingsOpen] = useState(false);

  const chatEndRef = useRef(null);
  const recognitionRef = useRef(null);

  const { sendMessage, lastMessage, readyState } = useWebSocket(socketUrl, {
    shouldReconnect: () => true,
    reconnectInterval: 3000,
  });

  const speak = (text) => {
    if ("speechSynthesis" in window) {
      window.speechSynthesis.cancel();
      const utterance = new SpeechSynthesisUtterance(text);
      utterance.rate = 1.3;
      utterance.pitch = 1;
      utterance.volume = volume;
      const voices = window.speechSynthesis.getVoices();
      const preferredVoice = voices.find(
        (v) => v.name.includes("Google") || v.name.includes("Microsoft")
      );
      if (preferredVoice) utterance.voice = preferredVoice;
      window.speechSynthesis.speak(utterance);
    }
  };

  // Theme Toggle Effect
  useEffect(() => {
    if (isDarkMode) {
      document.documentElement.classList.add("dark");
    } else {
      document.documentElement.classList.remove("dark");
    }
  }, [isDarkMode]);

  useEffect(() => {
    if (SpeechRecognition) {
      const recognition = new SpeechRecognition();
      recognition.continuous = false;
      recognition.interimResults = false;
      recognition.lang = "en-US";

      recognition.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        addHistory({ type: "user", text: transcript });
        sendMessage(transcript);
        setIsListening(false);
        setStatus("Processing...");
      };

      recognition.onerror = (event) => {
        setIsListening(false);
        setStatus("Ready");
        if (event.error === "not-allowed")
          speak("Please allow microphone access.");
      };

      recognition.onend = () => setIsListening(false);
      recognitionRef.current = recognition;
    }
  }, [sendMessage]);

  // Initial Welcome
  useEffect(() => {
    if (readyState === ReadyState.OPEN && !hasWelcomed) {
      setTimeout(() => {
        speak("Hello! I am Vox. Ready to assist.");
        addHistory({ type: "ai", text: "Hello! I am Vox. Ready to assist." });
        setHasWelcomed(true);
        setStatus("Ready");
      }, 500);
    }
  }, [readyState, hasWelcomed]);

  // Handle Incoming Messages
  useEffect(() => {
    if (lastMessage !== null) {
      try {
        const data = JSON.parse(lastMessage.data);
        if (data.type === "speak" && !data.text.includes("Hello! I am V.O.X")) {
          addHistory({ type: "ai", text: data.text });
          speak(data.text);
          setStatus("Speaking...");
          setIsSpeaking(true);
          setTimeout(() => {
            setIsSpeaking(false);
            setStatus("Ready");
          }, 3000);
        }
      } catch (e) {
        console.error("Parse error", e);
      }
    }
  }, [lastMessage]);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [history]);

  const toggleListening = (e) => {
    e.preventDefault();
    if (!recognitionRef.current) {
      speak("Speech recognition not supported.");
      return;
    }
    if (isListening) {
      recognitionRef.current.stop();
      setIsListening(false);
      setStatus("Ready");
    } else {
      try {
        recognitionRef.current.start();
        setIsListening(true);
        setStatus("Listening...");
      } catch (e) {
        console.error(e);
      }
    }
  };

  const addHistory = (item) => setHistory((prev) => [...prev, item]);
  const clearHistory = () => setHistory([]);

  const handleManualSubmit = (e) => {
    e.preventDefault();
    if (inputText.trim()) {
      sendMessage(inputText);
      addHistory({ type: "user", text: inputText });
      setInputText("");
      setStatus("Processing...");
    }
  };

  const connectionStatus = {
    [ReadyState.CONNECTING]: "Connecting",
    [ReadyState.OPEN]: "Online",
    [ReadyState.CLOSING]: "Offline",
    [ReadyState.CLOSED]: "Offline",
    [ReadyState.UNINSTANTIATED]: "Offline",
  }[readyState];

  return (
    <div className="w-full h-screen font-sans overflow-hidden flex flex-col relative transition-colors duration-500 bg-slate-50 dark:bg-slate-950 text-slate-800 dark:text-slate-100">
      {/* BACKGROUND TYPOGRAPHY HIGHLIGHT */}
      <div className="absolute inset-0 flex items-center justify-center pointer-events-none select-none z-0 overflow-hidden">
        <h1 className="text-[25vw] font-black tracking-tighter opacity-[0.03] dark:opacity-[0.04] text-slate-900 dark:text-white leading-none blur-sm transform scale-y-110">
          VOX
        </h1>
        {/* Glow effects */}
        <div className="absolute w-[40vw] h-[40vw] bg-purple-500/10 dark:bg-purple-600/10 blur-[100px] rounded-full top-[-10%] left-[-10%] animate-pulse-slow"></div>
        <div className="absolute w-[40vw] h-[40vw] bg-blue-500/10 dark:bg-blue-600/10 blur-[100px] rounded-full bottom-[-10%] right-[-10%] animate-pulse-slow"></div>
      </div>

      {/* Header */}
      <header className="flex-none p-6 md:p-8 flex justify-between items-start relative z-20">
        <div>
          <div className="flex items-center gap-2">
            <h1 className="text-3xl md:text-4xl font-extrabold tracking-tight text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-blue-500 dark:from-purple-400 dark:to-blue-400">
              V O X
            </h1>
            <div
              className={`px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider border ${
                isListening
                  ? "bg-red-500/10 border-red-500/30 text-red-600 dark:text-red-400"
                  : "bg-slate-200/50 dark:bg-slate-800/50 border-slate-300 dark:border-slate-700 text-slate-500 dark:text-slate-400"
              }`}
            >
              {status}
            </div>
          </div>
          <p className="text-sm text-slate-500 dark:text-slate-400 font-medium mt-1 ml-1 opacity-80">
            Voice Assistant
          </p>
        </div>

        <div className="flex flex-col items-end gap-3">
          {/* Connection Status */}
          <div className="flex items-center gap-2 px-3 py-1 bg-white/50 dark:bg-slate-900/50 backdrop-blur-md border border-slate-200 dark:border-slate-800 rounded-full shadow-sm">
            <div
              className={`w-2 h-2 rounded-full ${
                readyState === ReadyState.OPEN
                  ? "bg-emerald-500 animate-pulse"
                  : "bg-red-500"
              }`}
            />
            <span className="text-xs font-semibold text-slate-600 dark:text-slate-400 capitalize">
              {connectionStatus}
            </span>
          </div>
        </div>
      </header>

      {/* Chat Area - Floating Card */}
      <main className="flex-1 relative z-10 px-4 pb-6 flex flex-col justify-end max-w-4xl mx-auto w-full">
        <div className="flex flex-col h-[65vh] md:h-[70vh] bg-white/70 dark:bg-slate-900/70 backdrop-blur-2xl border border-white/40 dark:border-slate-700/50 rounded-[2rem] shadow-2xl overflow-hidden relative ring-1 ring-slate-900/5 dark:ring-white/5">
          {/* Messages */}
          <div className="flex-1 overflow-y-auto p-6 space-y-6 custom-scrollbar scroll-smooth">
            {history.length === 0 && (
              <div className="flex flex-col items-center justify-center h-full opacity-50">
                <Sparkles size={48} className="text-purple-400 mb-4" />
                <p className="text-slate-500 dark:text-slate-400 text-sm font-medium">
                  Ready for your command
                </p>
              </div>
            )}

            {history.map((msg, i) => (
              <div
                key={i}
                className={`flex gap-4 ${
                  msg.type === "user" ? "flex-row-reverse" : "flex-row"
                } group items-end`}
              >
                {/* Avatar */}
                <div
                  className={`w-9 h-9 rounded-full flex items-center justify-center shrink-0 shadow-lg ${
                    msg.type === "user"
                      ? "bg-gradient-to-br from-blue-500 to-indigo-600 text-white"
                      : "bg-gradient-to-br from-purple-500 to-pink-500 text-white"
                  }`}
                >
                  {msg.type === "user" ? (
                    <UserIcon size={16} />
                  ) : (
                    <BotIcon size={16} />
                  )}
                </div>

                {/* Bubble */}
                <div
                  className={`px-6 py-3.5 rounded-2xl max-w-[85%] md:max-w-[75%] shadow-sm text-sm md:text-base leading-relaxed ${
                    msg.type === "user"
                      ? "bg-blue-600 text-white rounded-br-sm"
                      : "bg-white dark:bg-slate-800 text-slate-700 dark:text-slate-200 border border-slate-100 dark:border-slate-700/50 rounded-bl-sm"
                  }`}
                >
                  {msg.text}
                </div>
              </div>
            ))}
            <div ref={chatEndRef} />
          </div>

          {/* Input Bar */}
          <div className="p-4 bg-white/50 dark:bg-slate-900/50 border-t border-slate-200/50 dark:border-slate-800/50 backdrop-blur-sm">
            <form
              onSubmit={handleManualSubmit}
              className="flex items-center gap-2 bg-white dark:bg-slate-950 border border-slate-200 dark:border-slate-800 rounded-full p-2 pl-6 shadow-inner focus-within:ring-2 focus-within:ring-purple-500/50 transition-all"
            >
              <input
                type="text"
                value={inputText}
                onChange={(e) => setInputText(e.target.value)}
                placeholder="Type a message..."
                className="flex-1 bg-transparent border-none text-sm md:text-base text-slate-800 dark:text-slate-200 placeholder-slate-400 focus:ring-0 outline-none h-full"
              />

              <div className="h-8 w-[1px] bg-slate-200 dark:bg-slate-800 mx-1"></div>

              {/* Integrated Mic Button */}
              <button
                onClick={toggleListening}
                type="button"
                className={`p-3 rounded-full transition-all duration-300 ${
                  isListening
                    ? "bg-red-500 text-white animate-pulse shadow-md"
                    : "text-slate-400 hover:text-purple-600 dark:hover:text-purple-400 hover:bg-slate-100 dark:hover:bg-slate-800"
                }`}
                title={isListening ? "Stop Listening" : "Start Listening"}
              >
                {isListening ? (
                  <Square size={18} fill="currentColor" />
                ) : (
                  <Mic size={20} />
                )}
              </button>

              <button
                type="submit"
                disabled={!inputText.trim()}
                className="p-3 bg-gradient-to-r from-purple-600 to-indigo-600 text-white rounded-full hover:shadow-lg hover:from-purple-500 hover:to-indigo-500 disabled:opacity-50 disabled:cursor-not-allowed transition-all active:scale-95"
              >
                <Send size={18} />
              </button>
            </form>
          </div>
        </div>
      </main>

      {/* Floating Settings Button & Menu */}
      <div className="absolute bottom-6 right-6 z-50 flex flex-col items-end gap-4">
        {/* Settings Menu Panel */}
        <div
          className={`bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 rounded-2xl shadow-2xl p-4 w-64 mb-2 origin-bottom-right transition-all duration-300 transform ${
            isSettingsOpen
              ? "scale-100 opacity-100 translate-y-0"
              : "scale-90 opacity-0 translate-y-4 pointer-events-none"
          }`}
        >
          <h3 className="text-sm font-semibold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
            <Settings size={16} /> System Controls
          </h3>

          {/* Volume */}
          <div className="mb-4">
            <div className="flex justify-between text-xs text-slate-500 dark:text-slate-400 mb-2">
              <span className="flex items-center gap-1">
                <Volume2 size={12} /> Volume
              </span>
              <span>{Math.round(volume * 100)}%</span>
            </div>
            <input
              type="range"
              min="0"
              max="1"
              step="0.1"
              value={volume}
              onChange={(e) => setVolume(parseFloat(e.target.value))}
              className="w-full h-1.5 bg-slate-200 dark:bg-slate-700 rounded-lg appearance-none cursor-pointer accent-purple-600"
            />
          </div>

          {/* Theme Toggle in Menu */}
          <div className="flex items-center justify-between mb-4 p-2 bg-slate-100 dark:bg-slate-800 rounded-lg">
            <span className="text-xs font-medium text-slate-700 dark:text-slate-300">
              Dark Mode
            </span>
            <button
              onClick={() => setIsDarkMode(!isDarkMode)}
              className={`relative w-10 h-5 rounded-full transition-colors duration-300 ${
                isDarkMode ? "bg-purple-600" : "bg-slate-400"
              }`}
            >
              <div
                className={`absolute top-1 left-1 w-3 h-3 bg-white rounded-full transition-transform duration-300 ${
                  isDarkMode ? "translate-x-5" : "translate-x-0"
                }`}
              ></div>
            </button>
          </div>

          {/* Clear History */}
          <button
            onClick={clearHistory}
            className="w-full py-2 text-xs font-medium text-red-500 hover:bg-red-50 dark:hover:bg-red-900/20 rounded-lg flex items-center justify-center gap-2 transition-colors"
          >
            <Trash2 size={14} /> Clear Conversation
          </button>
        </div>

        {/* Floating Action Button (FAB) */}
        <button
          onClick={() => setIsSettingsOpen(!isSettingsOpen)}
          className={`w-14 h-14 rounded-full shadow-2xl flex items-center justify-center transition-all duration-300 hover:scale-110 active:scale-95 ${
            isSettingsOpen
              ? "bg-slate-200 dark:bg-slate-800 text-slate-900 dark:text-white rotate-45"
              : "bg-gradient-to-br from-purple-600 to-indigo-600 text-white rotate-0"
          }`}
        >
          {isSettingsOpen ? <X size={24} /> : <Settings size={24} />}
        </button>
      </div>
    </div>
  );
}

export default App;
