# 🎨 ToonTwin

> An AI-powered web application that analyzes facial features from an uploaded portrait and matches you with your cartoon character twin!

---

## 📌 Overview

**ToonTwin** takes a user-uploaded image, extracts key facial traits (such as hair color, baldness, nose size, and accessories), and runs a weighted matching algorithm against a MongoDB character database to return your animated look-alike.

---

## 🛠 Tech Stack

### Frontend
* **HTML5 / CSS3 / Vanilla JavaScript** (No libraries or frameworks)
* **Fetch API & FormData** for handling file uploads

### Backend
* **Language:** Python 3.10+
* **Framework:** FastAPI
* **Database:** MongoDB (PyMongo)
* **Computer Vision:** OpenCV & MediaPipe Face Mesh

---

## 🚀 Key Features

* 📤 **Native Image Upload:** Drag-and-drop or select photo with client-side preview.
* 🔍 **Facial Trait Detection:** Extracts physical characteristics (hair color, baldness, nose scale, accessories).
* 🎯 **Weighted Matching Engine:** Evaluates user traits against character profiles stored in MongoDB.
* 🃏 **Interactive Match Card:** Displays the matched cartoon character alongside a breakdown of detected features.

---

## 📁 Project Structure

```text
ToonTwin/
├── frontend/                   # Vanilla Web Files
│   ├── index.html              # UI Layout & Form
│   ├── style.css              # Custom Styling
│   └── main.js                 # Fetch API & DOM Interactions
│
└── backend/                    # Python Backend
    ├── app.py                  # FastAPI Server & Routes
    ├── extractor.py            # OpenCV / MediaPipe Logic
    ├── db.py                   # MongoDB Connection & Queries
    ├── seed.py                 # Initial DB Population Script
    └── requirements.txt
