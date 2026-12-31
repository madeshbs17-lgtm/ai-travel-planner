
from app.tools.web_search import WebSearchTool


class TravelIntelligenceTool:

    def __init__(self):
        self.web = WebSearchTool()

    def get_events(
        self,
        destination: str,
        start_date: str,
        end_date: str
    ) -> list[dict]:

        query = (
            f"Upcoming events, festivals, exhibitions "
            f"and tourist activities in {destination} "
            f"between {start_date} and {end_date}"
        )

        return self.web.search(
            query=query,
            max_results=5
        )

    def get_safety_information(
        self,
        destination: str,
        start_date: str,
        end_date: str
    ) -> list[dict]:

        query = (
            f"Latest official travel advisories, protests, "
            f"strikes, road closures, transport disruptions "
            f"and safety alerts in {destination} "
            f"relevant to travel between "
            f"{start_date} and {end_date}"
        )

        return self.web.search(
            query=query,
            max_results=5
        )

    def get_travel_intelligence(
        self,
        destination: str,
        start_date: str,
        end_date: str
    ) -> dict:

        results = {
            "destination": destination,
            "start_date": start_date,
            "end_date": end_date,
            "events": [],
            "safety_alerts": [],
            "errors": [],
            "source": "Tavily",
            "verified": False
        }

        try:

            results["events"] = self.get_events(
                destination,
                start_date,
                end_date
            )

        except Exception:

            results["errors"].append(
                "Event search failed"
            )

        try:

            results["safety_alerts"] = (
                self.get_safety_information(
                    destination,
                    start_date,
                    end_date
                )
            )

        except Exception:

            results["errors"].append(
                "Safety search failed"
            )

        if len(results["errors"]) == 2:
            results["status"] = "failed"

        elif results["errors"]:
            results["status"] = "partial"

        else:
            results["status"] = "completed"

        return results
