
import logging
import time

from fastapi import FastAPI, HTTPException

from app.models.request import TripRequest
from app.graph.workflow import travel_graph


logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


app = FastAPI(
    title="AI Travel Planner",
    description="An agentic AI travel planning system powered by LangChain and LangGraph.",
    version="1.0.0"
)


@app.get("/")
def root():

    return {
        "message": "AI Travel Planner API",
        "version": "1.0.0",
        "documentation": "/docs"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "AI Travel Planner"
    }


@app.post("/plan-trip")
def plan_trip(request: TripRequest):

    try:

        start_time = time.perf_counter()

        initial_state = {
            "trip_request": request.model_dump(
                mode="json"
            ),
            "errors": []
        }

        result = travel_graph.invoke(
            initial_state
        )

        response = result["final_response"]

        execution_time = (
            time.perf_counter() - start_time
        )

        response["execution_time_seconds"] = round(
            execution_time, 2
        )

        logger.info(
            "Trip %s finished with status %s",
            response.get("trip_id"),
            response.get("status")
        )

        return response

    except Exception:

        logger.error("Travel workflow execution failed")

        raise HTTPException(
            status_code=500,
            detail="Travel plan generation failed"
        )
