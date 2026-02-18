import { useState } from "react";

const UploadResource = () => {
  const [formData, setFormData] = useState({
    title: "",
    type: "Article",
    description: "",
    difficulty: "Beginner",
    estimatedTime: "",
    isPremium: false,
  });

  const [file, setFile] = useState(null);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;

    setFormData({
      ...formData,
      [name]: type === "checkbox" ? checked : value,
    });
  };

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    const data = new FormData();

    // append text fields
    Object.keys(formData).forEach((key) => {
      data.append(key, formData[key]);
    });

    // append file
    if (file) {
      data.append("file", file);
    }

    let response =await fetch("/api/resources/upload", {
      method: "POST",
      body: data,
    });
    console.log(response)
 };

  return (
    <div className="min-h-screen px-8 py-12
                    bg-gray-50 dark:bg-gray-900
                    text-gray-900 dark:text-gray-100">

      <div className="max-w-2xl mx-auto bg-white dark:bg-gray-800
                      p-8 rounded-xl shadow">

        <h1 className="text-3xl font-bold mb-6">Upload Resource</h1>

        <form onSubmit={handleSubmit} className="space-y-4">

          <input
            type="text"
            name="title"
            placeholder="Title"
            required
            className="w-full p-3 border rounded"
            onChange={handleChange}
          />

          <select
            name="type"
            className="w-full p-3 border rounded"
            onChange={handleChange}
          >
            <option>Article</option>
            <option>Video</option>
            <option>PDF</option>
          </select>

          <textarea
            name="description"
            placeholder="Description"
            className="w-full p-3 border rounded"
            onChange={handleChange}
          />

          {/* 🔥 FILE INPUT */}
          <input
            type="file"
            accept=".pdf,.mp4,.docx"
            className="w-full p-3 border rounded"
            onChange={handleFileChange}
          />

          <select
            name="difficulty"
            className="w-full p-3 border rounded"
            onChange={handleChange}
          >
            <option>Beginner</option>
            <option>Intermediate</option>
            <option>Advanced</option>
          </select>

          <input
            type="number"
            name="estimatedTime"
            placeholder="Estimated time (minutes)"
            className="w-full p-3 border rounded"
            onChange={handleChange}
          />

          <label className="flex items-center gap-2">
            <input
              type="checkbox"
              name="isPremium"
              onChange={handleChange}
            />
            Premium Resource
          </label>

          <button
            type="submit"
            className="w-full py-3 bg-primary text-white rounded-lg
                       hover:opacity-90"
          >
            Upload Resource
          </button>

        </form>
      </div>
    </div>
  );
};

export default UploadResource;
