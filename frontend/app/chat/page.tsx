import ChatWindow from "@/components/ChatWindow";

export default function ChatPage() {
  return (
    <div className="h-screen flex flex-col bg-gray-50">
      <header className="bg-white border-b px-6 py-4">
        <h1 className="text-lg font-semibold text-gray-800">⚖️ LegalMind AI</h1>
        <p className="text-xs text-gray-400">Ask questions about your legal documents</p>
      </header>
      <div className="flex-1 overflow-hidden">
        <ChatWindow />
      </div>
    </div>
  );
}