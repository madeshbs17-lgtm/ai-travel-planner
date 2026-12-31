
from app.services.transport_service import TransportService


def transport_agent(state: dict) -> dict:

    try:

        request = state["trip_request"]

        service = TransportService()

        result = service.plan_transport(
            origin=request["origin"],
            destination=request["destination"],
            mode=request["transport"],
            travellers=len(request["travellers"])
        )

        return {
            "transport_data": result
        }

    except Exception as error:

        return {
            "transport_data": {},
            "errors": [
                f"Transport agent: {error}"
            ]
        }
