const dotenv = require("dotenv");
const mongoose = require("mongoose");
const app = require("./src/app");


dotenv.config();

const PORT = process.env.PORT || 5000;

/* ---------------- DB CONNECTION ---------------- */

mongoose
  .connect(process.env.MONGO_URI)
  .then(() => {
    console.log("✅ MongoDB connected");
  })
  .catch((err) => {
    console.error("❌ MongoDB connection failed:", err.message);
  });

/* ---------------- START SERVER ---------------- */

app.listen(PORT, () => {
  console.log(`🚀 Server running on http://localhost:${PORT}`);
});
