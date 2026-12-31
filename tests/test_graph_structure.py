
from app.graph.workflow import travel_graph

print("\n========== GRAPH STRUCTURE ==========\n")

print(
    travel_graph.get_graph().draw_mermaid()
)

print("\nGraph compiled successfully!")
