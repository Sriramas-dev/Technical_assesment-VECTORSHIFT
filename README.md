# Pipeline Builder

A node-based AI pipeline builder built using React and FastAPI as part of the VectorShift technical assessment.

## Features

- Drag-and-drop pipeline interface using React Flow
- Reusable BaseNode abstraction for scalable node architecture
- Dynamic TextNode with:
  - auto-resizing
  - variable detection using `{{variable}}`
  - dynamic input handles
- Multiple custom nodes:
  - Input
  - Output
  - LLM
  - Text
  - Filter
  - Transform
  - Merge
  - Condition
  - API
- Frontend + backend integration
- DAG (Directed Acyclic Graph) validation
- Node and edge analysis

---

## Tech Stack

### Frontend
- React
- React Flow
- Zustand
- JavaScript

### Backend
- FastAPI
- Python

---

## Project Structure

```bash
frontend/
backend/
README.md
