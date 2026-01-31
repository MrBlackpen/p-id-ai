// frontend/src/components/PNIDList.jsx
import { deletePNID } from "../services/api";

export default function PNIDList({ pnids, onDelete, onSelect }) {
  return (
    <div style={{ marginTop: 20 }}>
      <h3>Stored PNIDs</h3>

      <ul>
        {pnids.map(p => (
          <div
            key={p.pnid_id}
            style={{
              display: "flex",
              alignItems: "center",
              border: "1px solid #ddd",
              padding: 10,
              marginBottom: 10,
              cursor: "pointer"
            }}
            onClick={() => onSelect(p)}
          >
            {/* Thumbnail */}
            <div
              style={{
                width: 80,
                height: 60,
                background: "#f5f5f5",
                marginRight: 10
              }}
            >
              <span style={{ fontSize: 12 }}>IMG</span>
            </div>

            {/* Info */}
            <div style={{ flex: 1 }}>
              <b>{p.filename}</b>
              <br />
              <small>DB: {p.db_name}</small>
            </div>

            {/* Delete */}
            <button
              onClick={(e) => {
                e.stopPropagation();
                onDelete(p.pnid_id);
              }}
            >
              ❌
            </button>
          </div>
        ))}
      </ul>
    </div>
  );
}
