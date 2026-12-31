
from langgraph.graph import StateGraph, START, END

from app.graph.state import TravelState
from app.graph.node import validate_trip_node


def build_workflow():

    builder = StateGraph(TravelState)

    # Register nodes
    builder.add_node(
        "validate_trip",
        validate_trip_node
    )

    # Define edges
    builder.add_edge(START, "validate_trip")
    builder.add_edge("validate_trip", END)

    # Compile graph
    return builder.compile()


travel_graph = build_workflow()
