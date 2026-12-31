
import json
import requests
import streamlit as st

from datetime import date, timedelta


API_URL = "http://127.0.0.1:8000"


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title=" AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ AI Travel Planner")

st.caption(
    "AI-powered personalized travel planning "
    "using LangChain and LangGraph"
)


# ==========================================
# SIDEBAR INPUTS
# ==========================================

st.sidebar.header("Trip Preferences")

origin = st.sidebar.text_input(
    "Starting location",
    value="Chennai, Tamil Nadu"
)

destination = st.sidebar.text_input(
    "Destination",
    value="Ooty, Tamil Nadu"
)

start_date = st.sidebar.date_input(
    "Start date",
    value=date.today() + timedelta(days=1),
    min_value=date.today()
)

end_date = st.sidebar.date_input(
    "End date",
    value=start_date + timedelta(days=3),
    min_value=start_date
)

transport = st.sidebar.selectbox(
    "Transport mode",
    ["car", "train", "flight", "bus"]
)

budget = st.sidebar.number_input(
    "Total budget (INR)",
    min_value=500,
    value=30000,
    step=500
)

accommodation = st.sidebar.selectbox(
    "Accommodation",
    ["budget", "standard", "luxury", "hostel"]
)

food_preference = st.sidebar.selectbox(
    "Food preference",
    ["vegetarian", "non_vegetarian", "vegan", "any"]
)

travel_pace = st.sidebar.selectbox(
    "Travel pace",
    ["relaxed", "moderate", "fast"],
    index=1
)

interests = st.sidebar.multiselect(
    "Travel interests",
    [
        "nature",
        "adventure",
        "history",
        "culture",
        "shopping",
        "food",
        "photography",
        "relaxation"
    ],
    default=["nature", "adventure"]
)


# ==========================================
# TRAVELLER INFORMATION
# ==========================================

st.sidebar.subheader("Travellers")

traveller_count = st.sidebar.number_input(
    "Number of travellers",
    min_value=1,
    max_value=20,
    value=2,
    step=1
)

travellers = []

for i in range(int(traveller_count)):

    age = st.sidebar.number_input(
        f"Traveller {i + 1} age",
        min_value=0,
        max_value=120,
        value=22,
        key=f"traveller_age_{i}"
    )

    travellers.append({
        "age": int(age)
    })


generate = st.sidebar.button(
    "Generate Travel Plan",
    type="primary",
    use_container_width=True
)


# ==========================================
# API INTEGRATION
# ==========================================

if "travel_plan" not in st.session_state:

    st.session_state.travel_plan = None


if generate:

    if not origin.strip() or not destination.strip():

        st.error(
            "Please enter both origin and destination."
        )

    elif end_date < start_date:

        st.error("Invalid travel dates.")

    else:

        payload = {
            "origin": origin,
            "destination": destination,
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "transport": transport,
            "travellers": travellers,
            "budget": budget,
            "accommodation": accommodation,
            "food_preference": food_preference,
            "interests": interests,
            "travel_pace": travel_pace
        }

        st.session_state.travel_plan = None

        try:

            with st.spinner(
                "AI agents are preparing your travel plan..."
            ):

                response = requests.post(
                    f"{API_URL}/plan-trip",
                    json=payload,
                    timeout=300
                )

                response.raise_for_status()

                st.session_state.travel_plan = (
                    response.json()
                )

        except requests.exceptions.ConnectionError:

            st.error(
                "Cannot connect to FastAPI. "
                "Make sure the backend is running."
            )

        except requests.exceptions.Timeout:

            st.error(
                "Request timed out. Please try again."
            )

        except requests.exceptions.HTTPError:

            st.error(
                f"API error: {response.status_code}"
            )

            st.json(response.json())

        except Exception as error:

            st.error(
                f"Unexpected error: {type(error).__name__}"
            )


# ==========================================
# DISPLAY RESULTS
# ==========================================

plan = st.session_state.travel_plan


def money(value):

    if value is None:

        return "Unavailable"

    return f"₹{value:,.2f}"


def show_places(places):

    if not places:

        st.info("No information available.")
        return

    for place in places:

        with st.expander(
            place.get("name", "Unnamed place")
        ):

            st.write(
                "Address:",
                place.get(
                    "address",
                    place.get("location", "Unavailable")
                )
            )

            if place.get("distance_m") is not None:

                st.write(
                    "Distance from search centre:",
                    f"{place['distance_m'] / 1000:.2f} km"
                )

            if place.get("accommodation_type"):

                st.write(
                    "Type:",
                    place["accommodation_type"]
                )

            if place.get("source"):

                st.caption(
                    f"Source: {place['source']}"
                )


if plan:

    status = plan.get("status")

    if status == "completed":

        st.success("Travel plan generated successfully!")

    elif status == "partial":

        st.warning(
            "Travel plan generated with some missing information."
        )

    else:

        st.error("Travel planning failed.")

    st.header(
        f"{plan.get('origin')} → "
        f"{plan.get('destination')}"
    )

    transport_data = plan.get("transport") or {}
    budget_data = plan.get("budget") or {}
    itinerary = plan.get("itinerary") or {}

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Estimated total cost",
        money(budget_data.get("total_cost"))
    )

    col2.metric(
        "Remaining budget",
        money(budget_data.get("remaining_budget"))
    )

    col3.metric(
        "Distance",
        f"{transport_data.get('distance_km', 'N/A')} km"
    )

    col4.metric(
        "Travel duration",
        f"{transport_data.get('duration_hours', 'N/A')} hrs"
    )

    st.caption(
        f"Generated in "
        f"{plan.get('execution_time_seconds', 'N/A')} seconds"
    )


    # ======================================
    # RESULT TABS
    # ======================================

    (
        overview_tab,
        itinerary_tab,
        transport_tab,
        hotels_tab,
        food_tab,
        weather_tab,
        attractions_tab,
        safety_tab

    ) = st.tabs([

        "📊 Budget",
        "📅 Itinerary",
        "🚗 Transport",
        "🏨 Hotels",
        "🍽️ Restaurants",
        "🌤️ Weather",
        "📍 Attractions",
        "🛡️ Events & Safety"
    ])


    # ======================================
    # BUDGET TAB
    # ======================================

    with overview_tab:

        st.subheader("Budget Breakdown")

        if budget_data:

            categories = [
                "transport",
                "accommodation",
                "food",
                "activities",
                "miscellaneous",
                "contingency"
            ]

            chart_data = [
                {
                    "Category": category.title(),
                    "Cost": budget_data.get(category, 0)
                }
                for category in categories
            ]

            st.bar_chart(
                chart_data,
                x="Category",
                y="Cost"
            )

            for category in categories:

                st.write(
                    f"**{category.title()}:** "
                    f"{money(budget_data.get(category))}"
                )

            st.divider()

            st.write(
                "**Total estimated cost:**",
                money(budget_data.get("total_cost"))
            )

            st.write(
                "**Cost per person:**",
                money(budget_data.get("cost_per_person"))
            )

            if budget_data.get("within_budget"):

                st.success(
                    "Estimated trip cost is within budget."
                )

            else:

                st.warning(
                    "Estimated trip cost exceeds your budget."
                )

            st.caption(
                "All expenses are estimates, "
                "not confirmed booking prices."
            )

        else:

            st.info("Budget information unavailable.")


    # ======================================
    # ITINERARY TAB
    # ======================================

    with itinerary_tab:

        st.subheader("Personalized Daily Itinerary")

        if itinerary:

            st.write(
                itinerary.get("summary", "")
            )

            for day in itinerary.get("days", []):

                with st.expander(
                    f"Day {day['day']} — {day['date']}",
                    expanded=True
                ):

                    for activity in day.get(
                        "activities", []
                    ):

                        st.markdown(
                            f"**{activity.get('time')} — "
                            f"{activity.get('activity')}**"
                        )

                        st.write(
                            "Location:",
                            activity.get("location")
                        )

                        st.write(
                            "Estimated cost:",
                            money(
                                activity.get("estimated_cost")
                            )
                        )

                        if activity.get("notes"):

                            st.caption(activity["notes"])

                        st.divider()

                    daily_cost = sum(
                        activity.get("estimated_cost", 0)
                        for activity in day.get("activities", [])
                    )

                    st.write(
                        "**Daily listed activity cost:**",
                        money(daily_cost)
                    )

        else:

            st.warning("Itinerary is unavailable.")


    # ======================================
    # TRANSPORT TAB
    # ======================================

    with transport_tab:

        st.subheader("Transportation Details")

        if transport_data:

            st.write(
                "Mode:",
                transport_data.get("mode")
            )

            st.write(
                "Estimated transport cost:",
                money(transport_data.get("total_cost"))
            )

            st.write(
                "One-way distance:",
                transport_data.get("distance_km"),
                "km"
            )

            st.write(
                "One-way duration:",
                transport_data.get("duration_hours"),
                "hours"
            )

            if transport_data.get("mode") == "car":

                st.write(
                    "Fuel cost:",
                    money(transport_data.get("fuel_cost"))
                )

                st.write(
                    "Toll cost:",
                    money(transport_data.get("toll_cost"))
                )

                st.subheader("Recommended Rest Stops")

                for stop in transport_data.get(
                    "rest_stops", []
                ):

                    with st.expander(
                        f"After {stop['after_hours']} "
                        "driving hours"
                    ):

                        st.write("Restaurants")

                        for restaurant in stop.get(
                            "restaurants", []
                        ):

                            st.write(
                                restaurant.get("name"),
                                "—",
                                restaurant.get("address")
                            )

                        st.write("Fuel stations")

                        for station in stop.get(
                            "fuel_stations", []
                        ):

                            st.write(
                                station.get("name"),
                                "—",
                                station.get("address")
                            )

                for stop in transport_data.get(
                    "overnight_stays", []
                ):

                    st.subheader(
                        f"Overnight stay after "
                        f"{stop['after_hours']} hours"
                    )

                    show_places(
                        stop.get("hotels", [])
                    )

            else:

                st.write(
                    "Estimated one-way ticket per person:",
                    money(transport_data.get("ticket_cost"))
                )

                st.caption(
                    "Ticket prices and availability "
                    "are not verified."
                )

        else:

            st.warning("Transport information unavailable.")


    # ======================================
    # HOTELS TAB
    # ======================================

    with hotels_tab:

        st.subheader("Hotels and Hostels")

        show_places(plan.get("hotels", []))

        st.caption(
            "Accommodation prices and availability "
            "must be checked separately."
        )


    # ======================================
    # RESTAURANTS TAB
    # ======================================

    with food_tab:

        st.subheader("Restaurant Recommendations")

        show_places(plan.get("restaurants", []))


    # ======================================
    # WEATHER TAB
    # ======================================

    with weather_tab:

        st.subheader("Weather Forecast")

        weather = plan.get("weather", [])

        if weather:

            st.dataframe(
                weather,
                use_container_width=True,
                hide_index=True
            )

            st.line_chart(
                weather,
                x="date",
                y=[
                    "min_temperature",
                    "max_temperature"
                ]
            )

            st.caption(
                "Temperature in °C. Forecasts may change."
            )

        else:

            st.info(
                "Weather forecast is unavailable "
                "for the selected dates."
            )


    # ======================================
    # ATTRACTIONS TAB
    # ======================================

    with attractions_tab:

        st.subheader("Places to Visit")

        show_places(plan.get("attractions", []))


    # ======================================
    # EVENTS AND SAFETY TAB
    # ======================================

    with safety_tab:

        st.subheader("Upcoming Events")

        events = plan.get("events", [])

        if events:

            for event in events:

                st.markdown(
                    f"### {event.get('name')}"
                )

                st.write("Date:", event.get("date"))

                st.write(
                    "Location:",
                    event.get("location")
                )

                st.write(event.get("description"))

                st.write(
                    "Ticket price:",
                    money(event.get("ticket_price"))
                )

                if event.get("source_url"):

                    st.write(
                        "Source:",
                        event["source_url"]
                    )

                st.divider()

        else:

            st.info("No relevant events were retrieved.")

        st.subheader("Safety Alerts")

        alerts = plan.get("safety_alerts", [])

        if alerts:

            for alert in alerts:

                message = (
                    f"{alert.get('title')}: "
                    f"{alert.get('description')}"
                )

                severity = alert.get("severity")

                if severity == "high":

                    st.error(message)

                elif severity == "medium":

                    st.warning(message)

                else:

                    st.info(message)

                st.write(
                    "Recommendation:",
                    alert.get("recommendation")
                )

                if alert.get("source_url"):

                    st.write(
                        "Source:",
                        alert["source_url"]
                    )

        else:

            st.info("No relevant safety alerts were retrieved.")

        st.caption(
            "Search results may be incomplete. "
            "Absence of alerts does not guarantee safety."
        )


    # ======================================
    # ERRORS AND DISCLAIMERS
    # ======================================

    if plan.get("errors"):

        with st.expander("Workflow warnings"):

            for error in plan["errors"]:

                st.warning(error)

    with st.expander("Important disclaimers"):

        for disclaimer in plan.get("disclaimers", []):

            st.write(disclaimer)


    # ======================================
    # DOWNLOAD TRAVEL PLAN
    # ======================================

    st.divider()

    st.download_button(
        label="Download Travel Plan (JSON)",
        data=json.dumps(
            plan,
            indent=4,
            ensure_ascii=False
        ),
        file_name="travel_plan.json",
        mime="application/json",
        use_container_width=True
    )

else:

    st.info(
        "Enter your trip preferences in the sidebar "
        "and click Generate Travel Plan."
    )

    st.subheader("What this AI planner provides")

    st.markdown("""
    - Multi-mode transportation cost estimation
    - Age-based food expense calculation
    - Hotel and hostel recommendations
    - Restaurant and attraction discovery
    - Weather forecasts
    - Event discovery and safety information
    - Personalized daily itinerary
    - Complete budget breakdown
    """)
