import { useEffect, useState } from "react";

import { askQuestion } from "../api/chatbotApi";

import {
  getMessages,
  createSession,
} from "../api/sessionApi";

function ChatBox({
  sessionId,
  setCurrentSession,
}) {
  const [question, setQuestion] =
    useState("");

  const [messages, setMessages] =
    useState([]);

  const [loading, setLoading] =
    useState(false);

  const loadMessages = async (
    currentId = sessionId
  ) => {
    if (!currentId) {
      setMessages([]);
      return;
    }

    try {
      const data =
        await getMessages(
          currentId
        );

      setMessages(
        data.map((msg) => ({
          sender:
            msg.role === "user"
              ? "user"
              : "bot",

          text: msg.message,
        }))
      );
    } catch (error) {
      console.error(error);
    }
  };

  useEffect(() => {
    loadMessages();
  }, [sessionId]);

  const handleSend = async () => {
    if (!question.trim()) {
      return;
    }

    try {
      setLoading(true);

      let activeSessionId =
        sessionId;

      // Create session only when first message sent
      if (!activeSessionId) {
        const session =
        await createSession(
          question
        );

        activeSessionId =
          session.session_id;

        setCurrentSession(
          activeSessionId
        );
      }

      await askQuestion(
        question,
        activeSessionId
      );

      setQuestion("");

      await loadMessages(
        activeSessionId
      );

    } catch (error) {
      console.error(error);

      alert(
        "Failed to get answer"
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chat-box">

      <div className="chat-messages">

        {messages.map(
          (msg, index) => (
            <div
              key={index}
              className={`message ${
                msg.sender === "user"
                  ? "user-message"
                  : "bot-message"
              }`}
            >
              <strong>
                {msg.sender === "user"
                  ? "👤 You"
                  : "🤖 AI Assistant"}
              </strong>

              <p>{msg.text}</p>
            </div>
          )
        )}

        {loading && (
          <div className="loader">
            Thinking...
          </div>
        )}

      </div>

      <div className="chat-input">

        <input
          type="text"
          placeholder="Ask anything..."
          value={question}
          onChange={(e) =>
            setQuestion(
              e.target.value
            )
          }
          onKeyDown={(e) => {
            if (
              e.key === "Enter"
            ) {
              handleSend();
            }
          }}
        />

        <button
          onClick={handleSend}
          disabled={loading}
        >
          Send
        </button>

      </div>

    </div>
  );
}

export default ChatBox;