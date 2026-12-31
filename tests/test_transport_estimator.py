
from app.tools.transport_estimator import TransportEstimator

estimator = TransportEstimator()

for mode in ["train", "bus", "flight"]:

    result = estimator.estimate(
        origin="Chennai, Tamil Nadu",
        destination="New Delhi, India",
        mode="bus",
        travellers=2,
        travel_class="standard",
        round_trip=True
    )

    print(f"\n========== {mode.upper()} ==========\n")

    print("Distance:", result["distance_km"], "km")

    print("Duration:", result["duration_hours"], "hours")

    print("One-way ticket:", result["ticket_cost"])

    print("Total cost:", result["total_cost"])

    print("Cost per person:", result["cost_per_person"])

    print("Estimated:", result["is_estimated"])

    print(
        "Availability verified:",
        result["availability_verified"]
    )
