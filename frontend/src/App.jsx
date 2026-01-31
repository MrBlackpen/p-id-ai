import { useEffect, useState } from "react";
import UploadPNID from "./components/UploadPNID";
import PNIDList from "./components/PNIDList";
import PNIDGraph from "./components/PNIDGraph";
import { listPNIDs, deletePNID, fetchPNIDGraph } from "./services/api";
import KGChat from "./components/KGChat";
import PNIDImage from "./components/PNIDImage";

export default function App() {
  const [pnids, setPnids] = useState([]);
  const [selectedPNID, setSelectedPNID] = useState(null);
  const [graph, setGraph] = useState(null);

  async function refresh() {
    const data = await listPNIDs();
    setPnids(data);
  }

  useEffect(() => {
    refresh();
  }, []);

  useEffect(() => {
    if (!selectedPNID) {
      setGraph(null);
      return;
    }

    fetchPNIDGraph(selectedPNID.pnid_id)
      .then(setGraph)
      .catch(err => {
        console.error(err);
        setGraph(null);
      });
  }, [selectedPNID]);

  return (
    <div style={{ display: "flex", height: "100vh", width: "100vw" }}>
      
      {/* LEFT: GRAPH */}
      <div
        style={{
          width: "30%",
          minWidth: "30%",
          borderRight: "1px solid #ddd",
          padding: 10
        }}
      >
        <PNIDGraph graph={graph} />
      </div>

      {/* RIGHT: CONTROL / CHAT PANEL */}
      <div 
        style={{
          width: "70%",
          padding: 20,
          overflowY: "auto"
        }}
      >
        
        {!selectedPNID && (
          <>
            <h2>PNID AI System</h2>
            <UploadPNID onUpload={refresh} />

            <PNIDList
              pnids={pnids}
              onSelect={setSelectedPNID}
              onDelete={async (id) => {
                await deletePNID(id);
                refresh();
                setSelectedPNID(null);
              }}
            />
          </>
        )}

        {selectedPNID && (
          <>
            {/* HEADER */}
            <div style={{ marginBottom: 16 }}>
              <button onClick={() => setSelectedPNID(null)}>⬅ Back</button>
              <h3>{selectedPNID.filename}</h3>
              <small>
                Neo4j DB: <b>{selectedPNID.db_name}</b>
              </small>
            </div>

            {/* IMAGE */}
            <PNIDImage pnid={selectedPNID} />

            {/* CHAT */}
            <KGChat pnid={selectedPNID} />
          </>
        )}

      </div>

    </div>
  );
}
