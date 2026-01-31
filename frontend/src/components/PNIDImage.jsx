// frontend/src/components/PNIDImage.jsx
export default function PNIDImage({ pnid }) {
  const fileUrl = `http://127.0.0.1:8000/uploads/${pnid.pnid_id}/${pnid.filename}`;
  const isPdf = pnid.filename.toLowerCase().endsWith(".pdf");

  return (
    <div style={{ marginBottom: 20 }}>
      <h4>P&ID Diagram</h4>

      {isPdf ? (
        <iframe
          src={fileUrl}
          title="PNID PDF"
          style={{
            width: "100%",
            height: 400,
            border: "1px solid #ccc"
          }}
        />
      ) : (
        <img
          src={fileUrl}
          alt="PNID"
          style={{
            width: "100%",
            maxHeight: 400,
            objectFit: "contain",
            border: "1px solid #ccc"
          }}
        />
      )}
    </div>
  );
}
