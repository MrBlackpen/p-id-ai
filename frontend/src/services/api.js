// frontend/src/services/api.js
const API_BASE = "http://127.0.0.1:8000";

export async function uploadPNID(file) {
  const formData = new FormData();
  formData.append("file", file);

  const res = await fetch(`${API_BASE}/pnid/upload`, {
    method: "POST",
    body: formData
  });

  if (!res.ok) {
    throw new Error("Upload failed");
  }

  return res.json();
}

export async function listPNIDs() {
  const res = await fetch(`${API_BASE}/pnid/list`);
  if (!res.ok) throw new Error("Failed to fetch PNIDs");
  return res.json();
}

export async function deletePNID(pnid_id) {
  const res = await fetch(`${API_BASE}/pnid/${pnid_id}`, {
    method: "DELETE"
  });
  if (!res.ok) throw new Error("Delete failed");
}

export async function fetchPNIDGraph(pnid_id) {
  const res = await fetch(`${API_BASE}/pnid/${pnid_id}/graph`);
  if (!res.ok) throw new Error("Failed to load graph");
  return res.json();
}
