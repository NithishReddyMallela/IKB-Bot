import ReactMarkdown from 'react-markdown';
import React, { useState } from 'react';

export default function App() {
  const [query, setQuery] = useState("");
  const [messages, setMessages] = useState([]);
  const [isLoading, setIsLoading] = useState(false);

  const sendMessage = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    // 1. Add the user's question to the chat history
    const newMessages = [...messages, { role: "user", text: query }];
    setMessages(newMessages);
    setQuery(""); // Clear the input field
    setIsLoading(true);

    try {
      // 2. Call your FastAPI Backend (Make sure Uvicorn is running!)
      const response = await fetch("http://localhost:8000/api/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ query: query }),
      });

      if (!response.ok) {
        throw new Error(`Server Error: ${response.status}`);
      }

      const data = await response.json();

      // 3. Add IKB-Bot's answer to the chat history
      setMessages((prev) => [...prev, { role: "bot", text: data.answer }]);
      
    } catch (error) {
      console.error("Connection error:", error);
      setMessages((prev) => [...prev, { role: "bot", text: "Error: Could not connect to the backend server." }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: '600px', margin: '50px auto', fontFamily: 'sans-serif' }}>
      <h2>IKB-Bot HR Assistant</h2>
      
      {/* Chat Window */}
      <div style={{ border: '1px solid #ccc', height: '400px', overflowY: 'auto', padding: '20px', marginBottom: '10px', borderRadius: '8px', backgroundColor: '#fff' }}>
        {messages.length === 0 ? (
          <p style={{ color: '#888', textAlign: 'center' }}>Ask me an HR question...</p>
        ) : (
          messages.map((msg, index) => (
            <div key={index} style={{ textAlign: msg.role === "user" ? "right" : "left", marginBottom: "15px" }}>
              <div style={{ 
                background: msg.role === "user" ? "#007bff" : "#e9ecef", 
                color: msg.role === "user" ? "white" : "black",
                padding: "10px 15px", 
                borderRadius: "15px", 
                display: "inline-block",
                maxWidth: "80%"
              }}>
                <ReactMarkdown>{msg.text}</ReactMarkdown>
              </div>
            </div>
          ))
        )}
        {isLoading && <p style={{ color: '#888' }}>IKB-Bot is typing...</p>}
      </div>

      {/* Input Form */}
      <form onSubmit={sendMessage} style={{ display: 'flex', gap: '10px' }}>
        <input 
          type="text" 
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Type your question here..." 
          style={{ flex: 1, padding: '10px', borderRadius: '4px', border: '1px solid #ccc', color: '#000' }}
        />
        <button type="submit" disabled={isLoading} style={{ padding: '10px 20px', background: '#28a745', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>
          Send
        </button>
      </form>
    </div>
  );
}