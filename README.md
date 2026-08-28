# 🎨 ToonTwin

> An AI-powered web application that analyzes facial features from an uploaded portrait and matches you with your cartoon character twin!

---

## 📌 Overview

**ToonTwin** takes a user-uploaded image, extracts key facial traits (such as hair color, baldness, nose size, and glasses), and runs a weighted matching algorithm against a custom JSON character database to return your animated look-alike.

---

## 🛠 Tech Stack

### Frontend
* **Framework:** React / Next.js
* **Styling:** Tailwind CSS
* **HTTP Client:** Axios

### Backend
* **Platform:** Jakarta EE (Java 17+)
* **Server:** Apache Tomcat / Payara Server
* **JSON Processing:** Jackson (`jackson-databind`)
* **Feature Extraction Engine:** OpenCV / Vision API Integration

---

## 🚀 Key Features

* 📤 **Image Upload & Preview:** Drag-and-drop file upload with immediate client-side validation.
* 🔍 **Facial Trait Detection:** Extracts physical characteristics (hair color, hair presence, nose scale, accessories).
* 🎯 **Weighted Matching Engine:** Evaluates user traits against character profiles to compute similarity scores.
* 🃏 **Interactive Match Card:** Displays the matched cartoon character alongside a breakdown of detected features.

---

## 📁 Project Structure

```text
ToonTwin/
├── frontend/                   # React Application
│   ├── src/
│   │   ├── components/        # Dropzone, MatchCard, TraitBadge
│   │   ├── services/          # API integration (Axios)
│   │   └── App.jsx
│   └── package.json
│
└── backend/                    # Jakarta EE Web Application
    ├── src/
    │   └── main/
    │       ├── java/com/toontwin/
    │       │   ├── controller/ # Servlet Endpoints (/api/v1/match)
    │       │   ├── service/    # Feature Extraction & Matching Logic
    │       │   └── model/      # Data Models (Character, Trait)
    │       └── resources/
    │           └── characters.json # Character Database
    └── pom.xml
