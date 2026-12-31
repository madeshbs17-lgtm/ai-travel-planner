
class TransportCostCalculator:

    def calculate_car_cost(
        self,
        distance_km: float,
        mileage: float = 15.0,
        fuel_price: float = 105.0,
        toll_rate: float = 1.5,
        travellers: int = 1,
        round_trip: bool = True
    ) -> dict:

        if distance_km <= 0:
            raise ValueError("Distance must be positive")

        if mileage <= 0:
            raise ValueError("Mileage must be positive")

        if fuel_price <= 0:
            raise ValueError("Fuel price must be positive")

        if toll_rate < 0:
            raise ValueError("Toll rate cannot be negative")

        if travellers <= 0:
            raise ValueError("Travellers must be positive")

        total_distance = (
            distance_km * 2
            if round_trip
            else distance_km
        )

        fuel_required = total_distance / mileage

        fuel_cost = fuel_required * fuel_price

        toll_cost = total_distance * toll_rate

        total_cost = fuel_cost + toll_cost

        return {
            "mode": "car",
            "one_way_distance_km": distance_km,
            "total_distance_km": round(total_distance, 2),
            "round_trip": round_trip,
            "mileage_kmpl": mileage,
            "fuel_price_per_litre": fuel_price,
            "fuel_required_litres": round(fuel_required, 2),
            "fuel_cost": round(fuel_cost, 2),
            "toll_rate_per_km": toll_rate,
            "toll_cost": round(toll_cost, 2),
            "total_cost": round(total_cost, 2),
            "cost_per_person": round(
                total_cost / travellers, 2
            ),
            "currency": "INR",
            "is_estimated": True
        }
