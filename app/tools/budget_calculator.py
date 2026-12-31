
from math import ceil


class BudgetCalculator:

    ACCOMMODATION_RATES = {
        "hostel": 600,
        "budget": 1500,
        "standard": 3000,
        "luxury": 7000
    }

    FOOD_RATES = {
        "vegetarian": 500,
        "non_vegetarian": 650,
        "vegan": 600,
        "any": 550
    }

    def get_age_multiplier(self, age: int) -> float:

        if age <= 3:
            return 0.25

        elif age <= 12:
            return 0.5

        elif age <= 17:
            return 0.8

        elif age >= 60:
            return 0.8

        return 1.0

    def calculate(
        self,
        travellers: list[dict],
        total_days: int,
        total_nights: int,
        transport_cost: float,
        accommodation: str,
        food_preference: str,
        user_budget: float
    ) -> dict:

        total_people = len(travellers)

        room_rate = self.ACCOMMODATION_RATES[
            accommodation
        ]

        if accommodation == "hostel":

            accommodation_cost = (
                total_people
                * room_rate
                * total_nights
            )

        else:

            rooms = ceil(total_people / 2)

            accommodation_cost = (
                rooms
                * room_rate
                * total_nights
            )

        food_rate = self.FOOD_RATES[food_preference]

        daily_food_cost = sum(
            food_rate * self.get_age_multiplier(
                traveller["age"]
            )
            for traveller in travellers
        )

        food_cost = daily_food_cost * total_days

        activities_cost = (
            300 * total_people * total_days
        )

        miscellaneous_cost = (
            150 * total_people * total_days
        )

        subtotal = (
            transport_cost
            + accommodation_cost
            + food_cost
            + activities_cost
            + miscellaneous_cost
        )

        contingency = subtotal * 0.10

        total_cost = round(
            subtotal + contingency, 2
        )

        remaining_budget = round(
            user_budget - total_cost, 2
        )

        return {
            "transport": round(transport_cost, 2),
            "accommodation": round(
                accommodation_cost, 2
            ),
            "food": round(food_cost, 2),
            "activities": round(activities_cost, 2),
            "miscellaneous": round(
                miscellaneous_cost, 2
            ),
            "contingency": round(contingency, 2),
            "user_budget": user_budget,
            "total_cost": total_cost,
            "remaining_budget": remaining_budget,
            "within_budget": remaining_budget >= 0,
            "cost_per_person": round(
                total_cost / total_people, 2
            ),
            "daily_food_cost": round(
                daily_food_cost, 2
            ),
            "currency": "INR",
            "is_estimated": True
        }
