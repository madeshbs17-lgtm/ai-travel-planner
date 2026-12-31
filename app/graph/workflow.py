
from langgraph.graph import StateGraph, START, END

from app.graph.state import TravelState

from app.graph.node import (
    validate_trip_node,
    final_response_node
)

from app.graph.routing import (
    route_after_validation,
    route_after_budget
)

from app.agents.transport_agent import transport_agent
from app.agents.weather_agent import weather_agent
from app.agents.destination_agent import destination_agent
from app.agents.intelligence_agent import intelligence_agent
from app.agents.budget_agent import budget_agent
from app.agents.itinerary_agent import itinerary_agent


def build_graph():

    builder = StateGraph(TravelState)

    # Register nodes

    builder.add_node(
        "validate_trip",
        validate_trip_node
    )

    builder.add_node("transport", transport_agent)

    builder.add_node("weather", weather_agent)

    builder.add_node("destination", destination_agent)

    builder.add_node(
        "intelligence",
        intelligence_agent
    )

    builder.add_node("budget", budget_agent)

    builder.add_node("itinerary", itinerary_agent)

    builder.add_node(
        "final_response",
        final_response_node
    )

    # Entry point

    builder.add_edge(START, "validate_trip")

    # Conditional fan-out

    builder.add_conditional_edges(
        "validate_trip",
        route_after_validation,
        {
            "transport": "transport",
            "weather": "weather",
            "destination": "destination",
            "intelligence": "intelligence",
            "final_response": "final_response"
        }
    )

    # Wait for all four agents

    builder.add_edge(
        [
            "transport",
            "weather",
            "destination",
            "intelligence"
        ],
        "budget"
    )

    # Conditional budget routing

    builder.add_conditional_edges(
        "budget",
        route_after_budget,
        {
            "itinerary": "itinerary",
            "final_response": "final_response"
        }
    )

    builder.add_edge(
        "itinerary",
        "final_response"
    )

    builder.add_edge(
        "final_response",
        END
    )

    return builder.compile()


travel_graph = build_graph()
