import { useEffect, useState } from "react";

import {
  getSessions,
} from "../api/sessionApi";

function Sidebar({
  currentSession,
  setCurrentSession,
}) {

  const [sessions, setSessions] =
    useState([]);

  const loadSessions = async () => {

    try {

      const data =
        await getSessions();

      console.log(
        "Sessions:",
        data
      );

      // API returns array directly
      setSessions(data);

    } catch (error) {

      console.error(error);

    }
  };

  useEffect(() => {

    loadSessions();

  }, [currentSession]);

  const handleNewChat = () => {

    setCurrentSession(null);

  };

  return (
    <div className="sidebar">

      <button
        className="new-chat-btn"
        onClick={handleNewChat}
      >
        + New Chat
      </button>

      <div className="session-list">

        {sessions.map(
          (session) => (

            <div
              key={session.id}
              className={`session-item ${
                currentSession === session.id
                  ? "active"
                  : ""
              }`}
              onClick={() =>
                setCurrentSession(
                  session.id
                )
              }
            >
              {session.title}
            </div>

          )
        )}

      </div>

    </div>
  );
}

export default Sidebar;