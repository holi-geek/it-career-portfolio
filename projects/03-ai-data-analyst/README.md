# Project 03: AI Data Analyst & BI Web Application

## Overview
A full-stack web application designed to bridge the gap between raw tabular data and natural language business intelligence. Users can upload CSV datasets, receive automated data profiling, and query their data using plain English powered by an AI backend.

## Architectural Stack
- **Frontend:** React, TypeScript, Vite, Tailwind CSS, Lucide Icons, Axios
- **Backend:** FastAPI, Python, Pandas, Uvicorn, Pydantic
- **AI Integration:** Context-aware natural language querying pipeline executing dynamic Pandas operations

## Key Features
1. **Automated Data Profiling:** Instantly parses uploaded CSV files, counts rows/columns, inspects data schemas, and tracks state in memory.
2. **Natural Language Data Assistant ("Ask Your Data"):** Translates plain English queries (e.g., *"What is the total revenue?"* or *"What are the top-performing products?"*) into real-time dataset calculations.
3. **Concurrent Local Development:** Unified root workspace script executing both frontend and backend development servers simultaneously.

## Project Structure
```text
projects/03-ai-data-analyst/
├── backend/
│   ├── src/
│   │   └── main.py          # FastAPI server, endpoints, and data processing logic
│   ├── requirements.txt     # Python backend dependencies
│   └── venv/                # Python virtual environment
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── FileUpload.tsx  # CSV upload & profiling UI component
│   │   │   └── DataQuery.tsx   # AI natural language querying interface
│   │   ├── App.tsx             # Root React component layout
│   │   ├── main.tsx            # React DOM mounting
│   │   └── index.css           # Tailwind CSS imports
│   ├── package.json         # Frontend dependencies and Vite scripts
│   └── vite.config.ts       # Vite bundler configuration
└── README.md                # Project documentation



Getting Started & Installation
Prerequisites
Node.js & npm installed

Python 3.x installed

Running the Application (Concurrent Workspace Command)
From the root workspace directory, start both the FastAPI backend and React frontend concurrently:

Bash
npm run dev
Backend API: http://127.0.0.1:8000 (Interactive Docs: http://127.0.0.1:8000/docs)

Frontend UI: http://localhost:5173

Usage Guide
Launch the app using npm run dev.

Prepare a sample tabular CSV dataset (e.g., columns containing Product_Name, Sales, Category).

Upload the CSV via the AI Data Analyst Workspace upload zone to generate the automated profile.

Use the Ask Your Data assistant box to query metrics using plain English.

Backend API: http://127.0.0.1:8000 (Swagger Docs: http://127.0.0.1:8000/docs)

License
Licensed under the ISC License.