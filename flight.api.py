import requests
import os

API_KEY = os.getenv("AVIATIONSTACK_API_KEY")

def search_flights():

    url = "http://api.aviationstack.com/v1/flights"

    params = {
        "access_key": API_KEY,
        "dep_iata": "CCU",
        "arr_iata": "DEL"
    }

    try:
        response = requests.get(url, params=params)

        if response.status_code != 200:
            return "⚠️ Flight API error"

        data = response.json()

        flights = data.get("data", [])[:5]

        if not flights:
            return "⚠️ No flights found"

        result = "✈️ Live Flights:\n\n"

        for f in flights:
            airline = f.get("airline", {}).get("name", "N/A")
            flight_no = f.get("flight", {}).get("iata", "N/A")
            status = f.get("flight_status", "N/A")

            result += f"{airline} | {flight_no} | {status}\n"

        return result

    except Exception as e:
        return f"⚠️ Error: {str(e)}"