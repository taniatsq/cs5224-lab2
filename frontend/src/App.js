import { useState } from "react";
import { getFollowerCount } from "./api";

function App() {
  const [userId, setUserId] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSearch = () => {
    if (!userId.trim()) return;
    setLoading(true);
    setError(null);
    setResult(null);
    getFollowerCount(userId.trim())
      .then(data => setResult(data))
      .catch(err => setError(err.message))
      .finally(() => setLoading(false));
  };

  return (
    <div style={{ padding: "40px", fontFamily: "sans-serif" }}>
      <h1>Follower Count Lookup</h1>
      <div style={{ display: "flex", gap: "10px", marginBottom: "20px" }}>
        <input
          type="text"
          placeholder="Enter user ID..."
          value={userId}
          onChange={e => setUserId(e.target.value)}
          onKeyDown={e => e.key === "Enter" && handleSearch()}
          style={{ padding: "8px", fontSize: "16px", width: "300px" }}
        />
        <button
          onClick={handleSearch}
          style={{ padding: "8px 16px", fontSize: "16px", cursor: "pointer" }}
        >
          Search
        </button>
      </div>
      {loading && <p>Calculating...</p>}
      {error && <p style={{ color: "red" }}>Error: {error}</p>}
      {result && (
        <div style={{ fontSize: "24px" }}>
          User <strong>{result.user_id}</strong> has{" "}
          <strong>{result.follower_count.toLocaleString()}</strong> followers
        </div>
      )}
    </div>
  );
}

export default App;