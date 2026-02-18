const express = require("express");
const path = require("path");
const resourceRoutes = require("./routes/resourceRoutes");

const app = express();

app.use(express.json());
app.use(express.urlencoded({ extended: true })); // 🔥 REQUIRED

// Serve uploaded files
app.use("/uploads", express.static(path.join(__dirname, "../uploads")));

app.use("/api/resources", resourceRoutes);

module.exports = app;
