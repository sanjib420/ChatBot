import { useState } from "react";

import Sidebar from "./components/Sidebar";
import FileUpload from "./components/FileUpload";
import ChatBox from "./components/ChatBox";

import "./styles/Home.css";
import "./styles/Upload.css";
import "./styles/ChatBox.css";

function App() {

  const [currentSession, setCurrentSession] =
    useState(null);

  return (
    <div className="app-container">

      <Sidebar
        currentSession={currentSession}
        setCurrentSession={setCurrentSession}
      />

      <div className="main-card">

        <h1 className="title">
          CSV AI ChatBot
        </h1>

        <div className="section-card">
          <FileUpload />
        </div>

        <div className="section-card">

          <h2>
            Ask Questions
          </h2>

          <ChatBox
            sessionId={currentSession}
            setCurrentSession={setCurrentSession}
          />

        </div>

      </div>

    </div>
  );
}

export default App;