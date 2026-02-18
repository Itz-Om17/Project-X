const express = require("express");
const multer = require("multer");
const Resource = require("../models/Resource");
const path = require("path");
const fs =require("fs");

const router = express.Router();

/* ---------------- MULTER CONFIG ---------------- */
const uploadPath = path.join(__dirname, "../../uploads");

if (!fs.existsSync(uploadPath)) {
  fs.mkdirSync(uploadPath, { recursive: true });
}

const storage = multer.diskStorage({
  destination: (req, file, cb) => {
    cb(null, uploadPath);
  },
  filename: (req, file, cb) => {
    const uniqueName =
      Date.now() + "-" + Math.round(Math.random() * 1e9);
    cb(null, uniqueName + path.extname(file.originalname));
  },
});


const upload = multer({ storage });

/* ---------------- ROUTES ---------------- */

// Upload resource with file
router.post("/upload", upload.single("file"), async (req, res) => {
    console.log("BODY:", req.body);
  console.log("FILE:", req.file);

  if (!req.file) {
    return res.status(400).json({ message: "File not received" });
  }
  const resource = new Resource({
    title: req.body.title,
    type: req.body.type,
    description: req.body.description,
    difficulty: req.body.difficulty,
    estimatedTime: req.body.estimatedTime,
    isPremium: req.body.isPremium === "true",
    contentUrl: req.file ? `/uploads/${req.file.filename}` : "",
  });

  await resource.save();

  res.status(201).json(resource);
});

// Get all resources
router.get("/", async (req, res) => {
  const resources = await Resource.find().sort({ createdAt: -1 });
  res.json(resources);
});

module.exports = router;
