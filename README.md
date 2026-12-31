# AI Travel Planner

An agentic AI-powered travel planning application that generates personalized, budget-aware travel itineraries using LangChain, LangGraph, real-world API integrations and deterministic cost estimation.

## Overview

The application simplifies travel planning by coordinating six specialized agents responsible for transportation, weather, destination discovery, travel intelligence, budget calculation and itinerary generation.

Users can customize their destination, travel dates, transportation mode, budget, accommodation preferences, traveller ages, food preferences and interests.

## Features

- Multi-mode transportation estimation: car, train, flight and bus
- Road trip distance, duration, fuel and toll estimation
- Restaurant, fuel station and overnight stop discovery
- Hotel and hostel discovery
- Age-based food expense estimation
- Weather forecast integration
- Tourist attraction discovery
- Event discovery and travel safety intelligence
- Personalized daily itinerary generation
- Budget breakdown and affordability analysis
- Parallel agent execution using LangGraph
- Conditional routing and graceful error handling
- FastAPI REST backend
- Interactive Streamlit dashboard
- Downloadable JSON travel plans

## System Architecture

```mermaid
flowchart TD
    A[Streamlit Frontend] --> B[FastAPI Backend]
    B --> C[LangGraph Workflow]
    C --> D[Validate Trip Request]
    D --> E{Valid Request?}
    E -->|Yes| F[Transport Agent]
    E -->|Yes| G[Weather Agent]
    E -->|Yes| H[Destination Agent]
    E -->|Yes| I[Intelligence Agent]
    E -->|No| L[Final Response]
    F --> J[Budget Agent]
    G --> J
    H --> J
    I --> J
    J --> M{Budget Data Available?}
    M -->|Yes| K[Itinerary Agent]
    M -->|No| L
    K --> L
    L --> A
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM Integration | LangChain |
| Agent Orchestration | LangGraph |
| LLM Provider | Groq |
| Geocoding and Routing | Geoapify |
| Destination Discovery | Geoapify Places API |
| Weather Forecast | Open-Meteo |
| Web Search | Tavily |
| Backend | FastAPI |
| Frontend | Streamlit |
| Data Validation | Pydantic |
| Testing | Pytest, FastAPI TestClient and Python assertions |
| Version Control | Git and GitHub |

## Specialized Agents

| Agent | Responsibility |
|---|---|
| Transport Agent | Estimates transportation expenses, distance, duration and road trip stops |
| Weather Agent | Retrieves destination weather forecasts |
| Destination Agent | Discovers hotels, restaurants and tourist attractions |
| Intelligence Agent | Extracts relevant events and safety information from web search results |
| Budget Agent | Calculates estimated travel expenses using deterministic Python logic |
| Itinerary Agent | Generates personalized daily travel itineraries using structured LLM outputs |

## Project Structure

```text
intelligent-ai-travel-planner/
├── app/
│   ├── agents/
│   ├── config/
│   ├── graph/
│   ├── models/
│   ├── services/
│   └── tools/
├── api/
│   └── main.py
├── frontend/
│   └── app.py
├── tests/
├── data/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Clone the repository and navigate into the project directory.

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` and provide the required API keys.

## Running the Application

Start the FastAPI backend:

```bash
python -m uvicorn api.main:app --reload
```

Start the Streamlit frontend in a separate terminal:

```bash
python -m streamlit run frontend/app.py
```

Frontend: http://localhost:8501

API documentation: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Server health check |
| POST | `/plan-trip` | Generate a personalized travel plan |

## Engineering Highlights

- Parallel information gathering using LangGraph fan-out and fan-in patterns
- Conditional workflow routing based on request validation and data availability
- Shared state management with error reducers
- Pydantic-based request and structured output validation
- Automatic LLM retries and graceful failure handling
- Separation of deterministic calculations from generative AI tasks
- Source URL validation for extracted travel intelligence
- Modular architecture separating agents, tools, services and application interfaces

## Limitations

- Transportation fares, accommodation expenses and food costs are estimates.
- Live ticket prices, booking availability and hotel rates are not verified.
- Weather forecasts are limited by the provider's forecast window.
- Event and safety information depends on available search results.
- LLM-generated itineraries may contain inaccuracies and require user verification.
- The application currently runs locally and does not provide booking or payment functionality.

## Future Improvements

- Interactive route visualization
- Live transportation and accommodation pricing
- Automated budget-based replanning
- Persistent trip history
- LLM observability and evaluation
- Docker and cloud deployment