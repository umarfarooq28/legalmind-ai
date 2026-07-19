// components/ChatWindow.tsx
"use client";
import { useState, useRef, useEffect } from "react";
import { askQuestion, submitFeedback, Message, Citation,getToken } from "@/lib/api";
import {useRouter} from "next/navigation"
import CitationCard from "./CitationCard";

export default function ChatWindow() {
  const [messages, setMessages]   = useState<Message[]>([]);
  const [input, setInput]         = useState("");
  const [loading, setLoading]     = useState(false);
  const bottomRef                 = useRef<HTMLDivElement>(null);

  const router = useRouter();

  useEffect(() => {
    if(!getToken()){
      router.push("/loginpage");
    }
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function handleSend() {
    if (!input.trim() || loading) return;

    const userMsg: Message = {
      id     : Date.now().toString(),
      role   : "user",
      content: input,
    };

    const assistantMsg: Message = {
      id     : (Date.now() + 1).toString(),
      role   : "assistant",
      content: "",
    };

    setMessages((prev) => [...prev, userMsg, assistantMsg]);
    setInput("");
    setLoading(true);

    await askQuestion(
      input,
      3,
      // on each token — append to last message
      (token) => {
        setMessages((prev) => {
          const updated = [...prev];
          updated[updated.length - 1] = {
            ...updated[updated.length - 1],
            content: updated[updated.length - 1].content + token,
          };
          return updated;
        });
      },
      // on citations — attach to last message
      (citations) => {
        setMessages((prev) => {
          const updated = [...prev];
          updated[updated.length - 1] = {
            ...updated[updated.length - 1],
            citations,
          };
          return updated;
        });
        setLoading(false);
      }
    );
  }

  async function handleFeedback(msg: Message, rating: number) {
    await submitFeedback(
      msg.id,
      messages[messages.indexOf(msg) - 1]?.content || "",
      msg.content,
      rating,
      ""
    );
    alert(rating === 5 ? "Thanks for the positive feedback!" : "Thanks for your feedback!");
  }

  return (
    <div className="flex flex-col h-full">

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.length === 0 && (
          <div className="text-center text-gray-400 mt-20">
            <p className="text-2xl mb-2">⚖️</p>
            <p className="font-medium">LegalMind AI</p>
            <p className="text-sm">Ask any question about your legal documents</p>
          </div>
        )}

        {messages.map((msg) => (
          <div key={msg.id} className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"}`}>
            <div className={`max-w-2xl rounded-2xl px-4 py-3 ${
              msg.role === "user"
                ? "bg-blue-600 text-white"
                : "bg-white border border-gray-200 text-gray-800"
            }`}>
              <p className="whitespace-pre-wrap text-sm leading-relaxed">
                {msg.content}
                {loading && msg.role === "assistant" && msg.content === "" && (
                  <span className="animate-pulse">▋</span>
                )}
              </p>

              {/* Citations */}
              {msg.role === "assistant" && msg.citations && (
                <CitationCard citations={msg.citations} />
              )}

              {/* Feedback buttons */}
              {msg.role === "assistant" && msg.content && !loading && (
                <div className="flex gap-2 mt-2 pt-2 border-t border-gray-100">
                  <button
                    onClick={() => handleFeedback(msg, 5)}
                    className="text-xs text-gray-400 hover:text-green-500 transition"
                  >
                    👍 Helpful
                  </button>
                  <button
                    onClick={() => handleFeedback(msg, 1)}
                    className="text-xs text-gray-400 hover:text-red-500 transition"
                  >
                    👎 Not helpful
                  </button>
                </div>
              )}
            </div>
          </div>
        ))}
        <div ref={bottomRef} />
      </div>

      {/* Input */}
      <div className="border-t p-4 bg-white">
        <div className="flex gap-2 max-w-3xl mx-auto">
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && handleSend()}
            placeholder="Ask a question about your documents..."
            className="flex-1 border border-gray-200 rounded-xl px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
            disabled={loading}
          />
          <button
            onClick={handleSend}
            disabled={loading || !input.trim()}
            className="bg-blue-600 text-white px-5 py-3 rounded-xl text-sm font-medium hover:bg-blue-700 disabled:opacity-50 transition"
          >
            {loading ? "..." : "Send"}
          </button>
        </div>
      </div>
    </div>
  );
}