
from datetime import date

from app.tools.budget_calculator import BudgetCalculator


def budget_agent(state: dict) -> dict:

    try:

        request = state["trip_request"]

        transport = state.get("transport_data", {})

        if transport.get("total_cost") is None:

            raise ValueError(
                "Transport cost is unavailable"
            )

        start = date.fromisoformat(
            str(request["start_date"])
        )

        end = date.fromisoformat(
            str(request["end_date"])
        )

        total_nights = (end - start).days
        total_days = total_nights + 1

        calculator = BudgetCalculator()

        result = calculator.calculate(
            travellers=request["travellers"],
            total_days=total_days,
            total_nights=total_nights,
            transport_cost=transport["total_cost"],
            accommodation=request["accommodation"],
            food_preference=request["food_preference"],
            user_budget=request["budget"]
        )

        return {
            "budget_breakdown": result
        }

    except Exception as error:

        return {
            "budget_breakdown": {},
            "errors": [
                f"Budget agent: {error}"
            ]
        }
