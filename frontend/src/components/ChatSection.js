import { useState } from "react";

import { useEffect, useRef } from "react";

import axios from "axios";

import MessageBubble from "./MessageBubble";

function ChatSection() {

  const [query, setQuery] = useState("");

  const [messages, setMessages] = useState([]);

  const [loading, setLoading] = useState(false);

  const chatEndRef = useRef(null);

  // =====================================================
  // AUTO SCROLL
  // =====================================================

  useEffect(() => {

    chatEndRef.current?.scrollIntoView({
      behavior: "smooth"
    });

  }, [messages]);

  // =====================================================
  // ASK QUESTION
  // =====================================================

  async function askQuestion() {

    if (!query.trim()) return;

    const userMessage = {
      role: "user",
      text: query
    };

    setMessages(prev => [
      ...prev,
      userMessage
    ]);

    const currentQuery = query;

    setQuery("");

    try {

      setLoading(true);

      const response = await axios.post(
        "http://127.0.0.1:8000/ask",
        {
          query: currentQuery
        }
      );

      const aiMessage = {
        role: "assistant",
        text: response.data.answer,
        context: response.data.context
      };

      setMessages(prev => [
        ...prev,
        aiMessage
      ]);

    } catch (error) {

      console.error(error);

      setMessages(prev => [
        ...prev,
        {
          role: "assistant",
          text: "Failed to get response."
        }
      ]);

    } finally {

      setLoading(false);
    }
  }

  return (
    <>

      <div className="chat-box">

        {
            messages.length === 0 && (

                <div className="empty-state">

                <h1>
                    Enterprise RAG Assistant
                </h1>

                <p>
                    Upload PDFs and ask intelligent questions
                    about documents, reports, contracts,
                    financial statements, or research papers.
                </p>

                </div>
            )
        }

        {
          messages.map((msg, index) => (

            <div
            className={
                `message-wrapper ${msg.role}`
            }
            key={index}
            >

              <MessageBubble
                message={msg}
              />

            </div>
          ))
        }

        <div ref={chatEndRef}></div>

      </div>

      <div className="input-container">

        <div className="input-box">

          <input
            type="text"
            placeholder="Ask anything about your PDFs..."
            value={query}
            onChange={(e) =>
              setQuery(e.target.value)
            }
            onKeyDown={(e) => {

              if (e.key === "Enter") {

                askQuestion();
              }
            }}
          />

          <button onClick={askQuestion}>

            {
              loading
                ? "Thinking..."
                : "Send"
            }

          </button>

        </div>

      </div>

    </>
  );
}

export default ChatSection;