const API_URL =
  "http://localhost:8000";

export const createSession =
  async (
    title = "New Chat"
  ) => {

    const response =
      await fetch(
        `${API_URL}/sessions`,
        {
          method: "POST",
          headers: {
            "Content-Type":
              "application/json",
          },
          body: JSON.stringify({
            title,
          }),
        }
      );

    return await response.json();
  };

export const getSessions =
  async () => {

    const response =
      await fetch(
        `${API_URL}/sessions`
      );

    return await response.json();
  };

export const getMessages =
  async (sessionId) => {

    const response =
      await fetch(
        `${API_URL}/sessions/${sessionId}/messages`
      );

    return await response.json();
  };