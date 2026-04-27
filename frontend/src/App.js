import React, { useState, useEffect } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000";

function App() {
  const [query, setQuery]       = useState("");
  const [result, setResult]     = useState("");
  const [loading, setLoading]   = useState(false);
  const [businesses, setBusinesses] = useState([]);
  const [error, setError]       = useState("");

  useEffect(() => {
    axios.get(`${API}/businesses`)
      .then(r => setBusinesses(r.data.businesses))
      .catch(() => {});
  }, []);

  const analyze = async () => {
    if (!query.trim()) return;
    setLoading(true);
    setResult("");
    setError("");

    try {
      const response = await axios.post(`${API}/analyze`, { query });
      setResult(response.data.result);
    } catch (err) {
      setError(err.response?.data?.error || "Error connecting to API. Is the Flask server running?");
    } finally {
      setLoading(false);
    }
  };

  const handleKey = (e) => {
    if (e.key === "Enter") analyze();
  };

  const EXAMPLES = [
    "How is K Soul Chicken in San Francisco?",
    "chicken king dallas",
    "rowdy rooster in new york",
    "compare K Soul vs Minnie Bell",
    "Best chicken in New York",
    "what do people say about the sauce?",
  ];

  return (
    <div style={{ maxWidth: 720, margin: "40px auto", fontFamily: "sans-serif", padding: "0 20px" }}>
      <h2 style={{ marginBottom: 4 }}>🍗 Fried Chicken Reviewer</h2>
      <p style={{ color: "#666", marginTop: 0 }}>
        Ask anything — single business, comparisons, city-wide, or follow-up questions.
      </p>

      {/* Input */}
      <div style={{ display: "flex", gap: 8, marginBottom: 12 }}>
        <input
          type="text"
          placeholder='e.g. "How is K Soul Chicken?" or "Best chicken in New York"'
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={handleKey}
          style={{ flex: 1, padding: "10px 14px", fontSize: 15, borderRadius: 6, border: "1px solid #ccc" }}
        />
        <button
          onClick={analyze}
          disabled={loading || !query.trim()}
          style={{
            padding: "10px 20px", fontSize: 15, borderRadius: 6, cursor: "pointer",
            background: loading ? "#ccc" : "#0070f3", color: "#fff", border: "none"
          }}
        >
          {loading ? "..." : "Analyse"}
        </button>
      </div>

      {/* Example queries */}
      <div style={{ marginBottom: 20 }}>
        <span style={{ fontSize: 12, color: "#888" }}>Try: </span>
        {EXAMPLES.map(ex => (
          <button key={ex} onClick={() => setQuery(ex)}
            style={{ fontSize: 12, margin: "2px 4px", padding: "3px 8px", cursor: "pointer",
                     borderRadius: 4, border: "1px solid #ddd", background: "#f9f9f9" }}>
            {ex}
          </button>
        ))}
      </div>

      {/* Error */}
      {error && (
        <div style={{ padding: 12, background: "#fff0f0", borderRadius: 6,
                      border: "1px solid #ffcccc", color: "#c00", marginBottom: 16 }}>
          ❌ {error}
        </div>
      )}

      {/* Result */}
      {result && (
        <div style={{ background: "#f6f8fa", border: "1px solid #e1e4e8",
                      borderRadius: 8, padding: 20 }}>
          <pre style={{ whiteSpace: "pre-wrap", fontFamily: "inherit", margin: 0,
                        fontSize: 14, lineHeight: 1.7 }}>
            {result}
          </pre>
        </div>
      )}

      {/* Business list */}
      {businesses.length > 0 && (
        <div style={{ marginTop: 32 }}>
          <h4 style={{ marginBottom: 8, color: "#444" }}>📋 Available Businesses</h4>
          <div style={{ display: "flex", flexWrap: "wrap", gap: 6 }}>
            {businesses.map(b => (
              <button key={b} onClick={() => setQuery(`How is ${b}?`)}
                style={{ fontSize: 12, padding: "4px 10px", cursor: "pointer",
                         borderRadius: 12, border: "1px solid #ddd", background: "#fff" }}>
                {b}
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
