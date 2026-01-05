# 🚀 Visual Pipeline Builder

A modern, node-based visual editor for building, connecting, and validating data pipelines through an interactive drag-and-drop interface.

---

## ✨ Features

### 🧩 Node-Based Workflow Editor

* Drag and drop nodes onto a canvas
* Visually connect inputs and outputs using handles
* Zoom, pan, and navigate with minimap and controls

### 🏗️ Scalable Node Architecture

* All nodes are built on a reusable `BaseNode` abstraction
* Centralized layout, styling, and handle management
* Adding new node types requires minimal code

### 🧠 Built-in Node Types

* Input
* Output
* LLM
* Text
* Uppercase
* Concat
* Delay
* Condition
* JSON Parse

---

## 📝 Smart Text Node

* Auto-resizing text area for better readability
* Template variables using `{{variableName}}`
* Dynamic creation of input handles for each detected variable
* Visual data wiring into text templates

---

## 🎨 UI & UX

* Dark mode interface with a clean, modern look
* Consistent node styling across all node types
* Styled inputs, dropdowns, and text areas
* Explicit dropdown styling to ensure visibility in dark mode

---

## 🔗 Backend Integration

* Pipeline structure is sent to a backend service on submit
* Backend validates the pipeline by computing:

  * Number of nodes
  * Number of edges
  * Whether the pipeline is a Directed Acyclic Graph (DAG)
* Results are immediately shown to the user

**Example response:**

```json
{
  "num_nodes": 3,
  "num_edges": 2,
  "is_dag": true
}
```

---

## 🛠️ Tech Stack

### Frontend

* React
* ReactFlow
* Zustand
* Custom CSS

### Backend

* Python
* FastAPI

---

## 📂 Project Structure

```
visual-pipeline-builder/
├── frontend/
│   ├── src/
│   │   ├── nodes/
│   │   ├── ui.js
│   │   ├── toolbar.js
│   │   ├── submit.js
│   │   ├── store.js
│   │   └── App.js
│   └── package.json
│
├── backend/
│   └── main.py
│
└── README.md
```

---

## ▶️ Running Locally

### Frontend

```bash
cd frontend
npm install
npm start
```

Runs on `http://localhost:3000`

### Backend

```bash
cd backend
uvicorn main:app --reload
```

Runs on `http://localhost:8000`

---

## 🔮 Future Improvements

* Node execution engine
* Persisting and loading pipelines
* Custom configuration panels
* Enhanced error visualization
* Authentication and saved workflows

---

## 📌 Summary

This project explores how to design scalable visual programming tools with a strong focus on extensibility, maintainable architecture, and user experience.

