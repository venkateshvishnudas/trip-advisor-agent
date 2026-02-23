# Trip Advisor Agent

This project implements a simple AI Trip Advisor Agent that takes a user's desired destination and duration, then suggests a trip plan including places to visit and an estimated budget. It consists of a FastAPI backend and a React frontend.

## Features

-   **Input Destination & Duration**: Users can specify where they want to go and for how long.
-   **AI-Powered Trip Planning (Simulated)**: The backend simulates an AI agent generating a trip plan with places to visit and an estimated cost.
-   **Interactive Frontend**: A simple React application provides a user-friendly interface to interact with the agent.
-   **CORS Enabled**: Backend configured to allow requests from the frontend.

## Tech Stack

**Backend**:
-   **FastAPI**: A modern, fast (high-performance) web framework for building APIs with Python 3.7+.
-   **Pydantic**: Data validation and settings management using Python type hints.
-   **Uvicorn**: An ASGI server for running FastAPI applications.

**Frontend**:
-   **React**: A JavaScript library for building user interfaces.
-   **Axios**: Promise-based HTTP client for making API requests.

## Setup Instructions

Follow these steps to get the project up and running on your local machine.

### Prerequisites

-   Python 3.8+
-   Node.js (LTS version) & npm or yarn

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/trip-advisor-agent.git
cd trip-advisor-agent
```

### 2. Backend Setup (FastAPI)

Navigate to the `backend` directory, create a virtual environment, install dependencies, and run the server.

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
pip install -r requirements.txt
```

To run the backend server:

```bash
uvicorn main:app --reload
```
The backend will be running on `http://localhost:8000`.

### 3. Frontend Setup (React)

Open a **new terminal** and navigate to the `frontend` directory. Install dependencies and start the React development server.

```bash
cd ../frontend
npm install # or yarn install
```

To run the frontend application:

```bash
npm start # or yarn start
```
The frontend will open in your browser at `http://localhost:3000`.

## Usage

1.  Ensure both the FastAPI backend and React frontend servers are running.
2.  Open your web browser to `http://localhost:3000`.
3.  Enter your desired destination (e.g., "Paris", "Tokyo", "New York") and the duration of your trip in days.
4.  Click "Get Trip Plan" to see the AI agent's suggestions, including estimated costs and places to visit.

## Project Structure

```
trip-advisor-agent/
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   ├── requirements.txt
│   └── .gitignore
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── api.js
│   │   ├── App.css
│   │   ├── App.js
│   │   └── index.js
│   ├── package.json
│   └── .gitignore
└── README.md
```
