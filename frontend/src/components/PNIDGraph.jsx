// frontend/src/components/PNIDGraph.jsx
import ForceGraph2D from "react-force-graph-2d";

export default function PNIDGraph({ graph }) {
  if (!graph) {
    return <div style={{ padding: 20 }}>Select a PNID to view graph</div>;
  }

  return (
    <div style={{ height: "100%", border: "1px solid #ccc" }}>
      <ForceGraph2D
        graphData={{
          nodes: graph.nodes,
          links: graph.edges.map(e => ({
            source: e.from,
            target: e.to,
            label: e.type
          }))
        }}
        width={window.innerWidth * 0.3}
        height={window.innerHeight - 20}
        nodeLabel="id"
        linkLabel="label"
        nodeAutoColorBy="label"
        linkDirectionalArrowLength={4}
        linkDirectionalArrowRelPos={1}
      />
    </div>
  );
}
