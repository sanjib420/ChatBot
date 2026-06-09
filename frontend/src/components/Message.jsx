function Message({ sender, text }) {
  const isUser = sender === "user";

  return (
    <div
      className={`message ${
        isUser ? "user-message" : "bot-message"
      }`}
    >
      <div className="message-header">
        {isUser ? "👤 You" : "🤖 AI Assistant"}
      </div>

      <div className="message-text">
        {text}
      </div>
    </div>
  );
}

export default Message;