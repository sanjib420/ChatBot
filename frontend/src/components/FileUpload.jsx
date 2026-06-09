import { useState } from "react";
import { uploadCSV } from "../api/chatbotApi";

function FileUpload({ setUploaded }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleUpload = async () => {
    if (!file) {
      alert("Please select a CSV file");
      return;
    }

    try {
      setLoading(true);

      await uploadCSV(file);


      alert("✅ File uploaded successfully");
    } catch (error) {
      console.error(error);
      alert("❌ Upload Failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="upload-section">
      <input
        type="file"
        accept=".csv"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button
        onClick={handleUpload}
        disabled={loading}
      >
        {loading ? "Uploading..." : "Upload CSV"}
      </button>
    </div>
  );
}

export default FileUpload;