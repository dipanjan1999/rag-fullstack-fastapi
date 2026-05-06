import "./App.css";

import UploadSection from "./components/UploadSection";
import ChatSection from "./components/ChatSection";

function App() {

  return (
    <div className="app-container">

      <div className="sidebar">

        <div className="logo-section">

          <h1>
            Enterprise RAG
          </h1>

          <p>
            FastAPI + ChromaDB + Azure Embeddings + OpenRouter
          </p>

        </div>

        <div className="upload-card">

          <h2>
            Upload PDF
          </h2>

          <UploadSection />

        </div>

      </div>

      <div className="chat-container">

        <ChatSection />

      </div>

    </div>
  );
}

export default App;