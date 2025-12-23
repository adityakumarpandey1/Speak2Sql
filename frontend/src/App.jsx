console.log("APP LOADED FROM:", import.meta.url);

import React, { useState } from "react";
import { uploadFile, askQuery, getVisualization } from "./services/api";
import Chart from "./components/Chart";

function App() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [sql, setSql] = useState("");
  const [result, setResult] = useState([]);
  const [chartData, setChartData] = useState(null);

  const handleUpload = async () => {
    const res = await uploadFile(file);
    alert("File uploaded successfully!");
  };

  const handleQuery = async () => {
    const res = await askQuery(question);
    setSql(res.sql);
    setResult(res.result);
  };

  const handleChart = async (type) => {
    const res = await getVisualization(sql, type);
    setChartData(res);
  };

  return (
    <div className="p-6 font-mono">
      <h1 className="text-3xl font-bold mb-4">Natural Language → SQL Engine</h1>

      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload} className="bg-blue-500 text-white px-4 py-2 m-2">
        Upload File
      </button>

      <textarea
        className="border w-full p-2"
        placeholder="Ask a question..."
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button onClick={handleQuery} className="bg-green-500 text-white px-4 py-2 mt-3">
        Run Query
      </button>

      {sql && (
        <>
          <p className="mt-4 font-bold">Generated SQL:</p>
          <pre className="bg-gray-200 p-2">{sql}</pre>
        </>
      )}

      {result.length > 0 && (
        <div className="mt-6">
          <table className="w-full border">
            <thead>
              <tr>
                {Object.keys(result[0]).map((key) => (
                  <th className="border p-2">{key}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {result.map((row) => (
                <tr>
                  {Object.values(row).map((val) => (
                    <td className="border p-2">{val}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <div className="mt-4 flex gap-4">
        <button onClick={() => handleChart("bar")} className="bg-purple-500 text-white px-4 py-2">
          Bar Chart
        </button>
        <button onClick={() => handleChart("pie")} className="bg-pink-500 text-white px-4 py-2">
          Pie Chart
        </button>
      </div>

      {chartData && <Chart data={chartData} />}
    </div>
  );
}

export default App;
