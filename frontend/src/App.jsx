// import { useState } from "react";
// import axios from "axios";

// function App() {
//   const [query, setQuery] = useState("");
//   const [result, setResult] = useState(null);
//   const [loading, setLoading] = useState(false);

//   const handleOptimize = async () => {
//     if (!query.trim()) return;

//     setLoading(true);
//     setResult(null);

//     try {
//       const response = await axios.post(
//         "http://127.0.0.1:5001/optimize",
//         {
//           query,
//           use_llm: false,
//         }
//       );

//       setResult(response.data.data);
//     } catch (error) {
//       alert("Optimization failed");
//     }

//     setLoading(false);
//   };

//   return (
//     <div style={{ padding: "30px", fontFamily: "Arial" }}>
//       <h1>AI SQL Query Optimizer</h1>

//       <textarea
//         rows="6"
//         style={{ width: "100%", marginBottom: "10px" }}
//         placeholder="Enter SQL query..."
//         value={query}
//         onChange={(e) => setQuery(e.target.value)}
//       />

//       <button onClick={handleOptimize} disabled={loading}>
//         {loading ? "Optimizing..." : "Optimize Query"}
//       </button>

//       {result && (
//         <div style={{ marginTop: "30px" }}>
//           <h2>Results</h2>

//           <p><strong>Strategy:</strong> {result.strategy}</p>
//           <p><strong>Complexity:</strong> {result.complexity_level} ({result.complexity_score})</p>
//           <p><strong>Cost Before:</strong> {result.cost_before}</p>


//           <h3>Cost Before</h3>
//           <pre>{JSON.stringify(result.cost_before, null, 2)}</pre>

//           <h3>Cost After</h3>
//           <pre>{JSON.stringify(result.cost_after, null, 2)}</pre>

//           <h3>Improvement (%)</h3>
//           <pre>{JSON.stringify(result.improvement_percent, null, 2)}</pre>




//           <p><strong>Cost After:</strong> {result.cost_after}</p>
//           <p><strong>Improvement %:</strong> {result.improvement_percent}</p>
//           <p><strong>LLM Used:</strong> {result.llm_used ? "Yes" : "No"}</p>

//           <h3>Optimized Query</h3>
//           <pre>{result.optimized_query}</pre>

//           <h3>Execution Plan</h3>
//           <pre>{JSON.stringify(result.execution_plan_after, null, 2)}</pre>
//         </div>
//       )}
//     </div>
//   );
// }

// export default App;














import { useState } from "react";
import axios from "axios";

export default function App() {
  const [query, setQuery] = useState("");
  const [useLLM, setUseLLM] = useState(true);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleOptimize = async () => {
    if (!query.trim()) return;

    setLoading(true);
    setResult(null);

    try {
      const res = await axios.post("http://localhost:5001/optimize", {
        query,
        use_llm: useLLM,
      });

      setResult(res.data.data);
    } catch (err) {
      alert("Error optimizing query");
    }

    setLoading(false);
  };

  return (
    <div style={styles.container}>
      {/* HEADER */}
      <header style={styles.header}>
        <h1>AI SQL Optimizer</h1>
        <p>Multi-Cloud Cost Analysis + Intelligent Optimization</p>
      </header>

      {/* INPUT PANEL */}
      <div style={styles.card}>
        <h2>Query Input</h2>

        <textarea
          placeholder="Enter SQL query..."
          style={styles.textarea}
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />

        <div style={styles.controls}>
          <label>
            <input
              type="checkbox"
              checked={useLLM}
              onChange={() => setUseLLM(!useLLM)}
            />
            Enable AI Optimization
          </label>

          <button onClick={handleOptimize} style={styles.button}>
            {loading ? "Processing..." : "Analyze & Optimize"}
          </button>
        </div>
      </div>

      {/* RESULTS */}
      {result && (
        <div style={styles.results}>
          {/* COST SECTION */}
          <div style={styles.card}>
            <h2>Cost Comparison</h2>

            <div style={styles.grid}>
              {["aws", "gcp", "azure"].map((p) => (
                <div key={p} style={styles.platformCard}>
                  <h3>{p.toUpperCase()}</h3>
                  <p>Before: {result.cost_before[p]}</p>
                  <p>After: {result.cost_after[p]}</p>
                  <p style={styles.improve}>
                    {result.improvement_percent[p]}%
                  </p>
                </div>
              ))}
            </div>
          </div>

          {/* QUERY SECTION */}
          <div style={styles.card}>
            <h2>Optimized Query</h2>
            <pre style={styles.code}>{result.optimized_query}</pre>
          </div>

          {/* META INFO */}
          <div style={styles.card}>
            <h2>Analysis</h2>
            <p><strong>Complexity:</strong> {result.complexity_level}</p>
            <p><strong>Score:</strong> {result.complexity_score}</p>
            <p><strong>LLM Used:</strong> {result.llm_used ? "Yes" : "No"}</p>
          </div>

          {/* EXECUTION PLAN */}
          <div style={styles.card}>
            <h2>Execution Plan</h2>
            <pre style={styles.code}>
              {JSON.stringify(result.execution_plan_after, null, 2)}
            </pre>
          </div>

          {/* <h2>Execution Plan</h2>
            <div style={styles.planContainer}>
              {renderPlan(result.execution_plan_after)}
            </div> */}

          {/* EXPLANATION */}
          <div style={styles.card}>
            <h2>Explanation</h2>
            <p>{result.explanation}</p>
          </div>
        </div>
      )}
    </div>
  );
}



// function renderPlan(node, level = 0) {
//   return (
//     <div style={{ marginLeft: level * 20 }}>
//       <div style={styles.planNode}>
//         <strong>{node.node_type}</strong>
//         {node.table && <span> ({node.table})</span>}
//         <span style={styles.cost}>Cost: {node.cost}</span>
//       </div>

//       {node.children &&
//         node.children.map((child, i) => (
//           <div key={i}>{renderPlan(child, level + 1)}</div>
//         ))}
//     </div>
//   );
// }




const styles = {
  container: {
    padding: "30px",
    background: "#0f172a",
    color: "white",
    minHeight: "100vh",
    fontFamily: "Segoe UI",
  },

  header: {
    marginBottom: "30px",
  },

  card: {
    background: "#1e293b",
    padding: "20px",
    borderRadius: "10px",
    marginBottom: "20px",
  },

  textarea: {
    width: "100%",
    height: "120px",
    background: "#0f172a",
    color: "white",
    border: "1px solid #334155",
    borderRadius: "6px",
    padding: "10px",
    marginTop: "10px",
  },

  controls: {
    marginTop: "15px",
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
  },

  button: {
    padding: "10px 20px",
    background: "#3b82f6",
    border: "none",
    borderRadius: "6px",
    color: "white",
    cursor: "pointer",
  },

  results: {
    marginTop: "20px",
  },

  grid: {
    display: "flex",
    gap: "15px",
  },

  platformCard: {
    flex: 1,
    background: "#0f172a",
    padding: "15px",
    borderRadius: "8px",
    textAlign: "center",
  },

  improve: {
    color: "#22c55e",
    fontWeight: "bold",
  },

  code: {
    background: "#0f172a",
    padding: "10px",
    borderRadius: "6px",
    overflowX: "auto",
  },
};