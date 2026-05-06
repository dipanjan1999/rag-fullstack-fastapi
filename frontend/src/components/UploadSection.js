import { useState } from "react";

import axios from "axios";

function UploadSection() {

  const [file, setFile] = useState(null);

  const [loading, setLoading] = useState(false);

  const [message, setMessage] = useState("");

  // =====================================================
  // FILE CHANGE
  // =====================================================

  function handleFileChange(event) {

    setFile(event.target.files[0]);
  }

  // =====================================================
  // UPLOAD
  // =====================================================

  async function uploadFile() {

    if (!file) {

      alert("Choose PDF");

      return;
    }

    try {

      setLoading(true);

      const formData = new FormData();

      formData.append("file", file);

      const response = await axios.post(
        "http://127.0.0.1:8000/upload_pdf",
        formData
      );

      setMessage(response.data.message);

    } catch (error) {

      console.error(error);

      setMessage("Upload failed");

    } finally {

      setLoading(false);
    }
  }

  return (

    <>

      <input
        type="file"
        accept=".pdf"
        onChange={handleFileChange}
      />

      <button onClick={uploadFile}>

        {
          loading
            ? "Uploading..."
            : "Upload"
        }

      </button>

      {
        message && (

          <p className="upload-status">

            {message}

          </p>
        )
      }

    </>
  );
}

export default UploadSection;