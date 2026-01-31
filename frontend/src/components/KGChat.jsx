// frontend/src/components/KGChat.jsx
import { useState } from "react";

export default function KGChat({ pnid }) {
  const [q, setQ] = useState("");
  const [a, setA] = useState("");

  async function ask() {
    const res = await fetch(
      `http://127.0.0.1:8000/chat/${pnid.pnid_id}`,
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: q })
      }
    );
    const data = await res.json();
    setA(data.answer);
  }

  return (
    <div style={{ marginTop: 20 }}>
      <h3>KG Chat</h3>
      <input
        value={q}
        onChange={e => setQ(e.target.value)}
        placeholder="Ask about this PNID..."
        style={{ width: "100%" }}
      />
      <button onClick={ask}>Ask</button>
      <p>{a}</p>
    </div>
  );
}
