import axios from "axios";
import { API_URL } from "../config";

export const uploadCSV = async (file) => {
  const formData = new FormData();

  formData.append("file", file);

  const response = await axios.post(
    `${API_URL}/upload`,
    formData,
    {
      headers: {
        "Content-Type":
          "multipart/form-data",
      },
    }
  );

  return response.data;
};

export const askQuestion = async (
  question,
  sessionId
) => {

  const response =
    await axios.post(
      `${API_URL}/query`,
      {
        question,
        session_id: sessionId,
      }
    );

  return response.data;
};