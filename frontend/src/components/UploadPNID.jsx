// frontend/src/components/UploadPNID.jsx
import { useState } from "react";
import { uploadPNID } from "../services/api";

const API_BASE = "http://127.0.0.1:8000";

export default function UploadPNID({ onUpload }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  async function handleUpload() {
    if (!file) return;

    setLoading(true);
    try {
      // 1️⃣ Upload file
      const result = await uploadPNID(file);

      // 2️⃣ Trigger PNID processing (LLM → Neo4j)
      await fetch(`${API_BASE}/pnid/${result.pnid_id}/process`, {
        method: "POST"
      });

      // 3️⃣ Update UI
      onUpload(result);
      alert("PNID uploaded & processed successfully ✅");
    } catch (err) {
      console.error(err);
      alert("Upload or processing failed ❌");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ border: "1px solid #ccc", padding: 16 }}>
      <h3>Upload PNID</h3>

      <input
        type="file"
        accept=".png,.jpg,.jpeg,.pdf,.csv"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <br /><br />

      <button onClick={handleUpload} disabled={loading}>
        {loading ? "Uploading & Processing..." : "Upload"}
      </button>
    </div>
  );
}
