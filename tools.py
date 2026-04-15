import requests
import os
from typing import Optional, Dict
from datetime import datetime, timedelta

# Optional imports
try:
    from google.oauth2 import service_account
    from googleapiclient.discovery import build as google_build
except:
    service_account = None
    google_build = None


# =========================
# 🔹 GOOGLE FORM BOOKING
# =========================
def book_service(name: str, service: str, extra: Optional[Dict] = None) -> str:

    url = os.getenv("GOOGLE_FORM_URL")

    # 🔥 Replace with your real entry IDs
    data = {
        "entry.YOUR_NAME_ID": name,
        "entry.YOUR_SERVICE_ID": service
    }

    if extra:
        for k, v in extra.items():
            data[f"extra_{k}"] = str(v)

    if url:
        try:
            requests.post(url, data=data, timeout=5)
            return f"✅ Booking submitted for {name} ({service})"
        except Exception:
            return "❌ Booking failed"

    return f"(SIMULATED) Booking for {name} ({service})"


# =========================
# 🔹 TEACHER SEARCH
# =========================
def search_teacher(location):
    return [
        {"name": "Anita Sharma", "location": location},
        {"name": "Rahul Sir", "location": location}
    ]


# =========================
# 🔹 DOCTOR SEARCH (GOOGLE API)
# =========================
def search_doctor(specialty="doctor", location="Kolkata"):

    api_key = os.getenv("GOOGLE_PLACES_API_KEY")

    if not api_key:
        return [{"name": "Dr. Demo", "clinic": "Demo Clinic", "address": location, "phone": "N/A"}]

    try:
        query = f"{specialty} in {location}"
        url = f"https://maps.googleapis.com/maps/api/place/textsearch/json?query={query}&key={api_key}"

        response = requests.get(url)
        data = response.json()

        results = []

        for place in data.get("results", [])[:3]:
            results.append({
                "name": place.get("name"),
                "clinic": place.get("name"),
                "address": place.get("formatted_address"),
                "phone": "Check Google",
                "rating": place.get("rating")
            })

        return results

    except Exception:
        return [{"name": "Error fetching doctors"}]


# =========================
# 🔹 FLIGHT SEARCH
# =========================
def search_flights(origin="Kolkata", destination="Delhi"):

    flights = [
        {"flight": "IndiGo 6E123", "time": "09:00", "price": "₹4500"},
        {"flight": "Vistara UK456", "time": "14:30", "price": "₹5200"},
    ]

    result = f"✈️ Flights from {origin} to {destination}:\n\n"

    for f in flights:
        result += f"{f['flight']} | {f['time']} | {f['price']}\n"

    return result


# =========================
# 🔹 CALENDAR BOOKING
# =========================
def book_doctor_calendar(name, date, time_str="10:00"):

    sa_file = os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE")
    calendar_id = os.getenv("GOOGLE_CALENDAR_ID")

    if service_account and google_build and sa_file and os.path.exists(sa_file) and calendar_id:
        try:
            creds = service_account.Credentials.from_service_account_file(
                sa_file,
                scopes=["https://www.googleapis.com/auth/calendar"]
            )

            service = google_build('calendar', 'v3', credentials=creds)

            start = datetime.fromisoformat(f"{date}T{time_str}")
            end = start + timedelta(minutes=30)

            event = {
                'summary': f"Doctor Appointment - {name}",
                'start': {'dateTime': start.isoformat(), 'timeZone': 'Asia/Kolkata'},
                'end': {'dateTime': end.isoformat(), 'timeZone': 'Asia/Kolkata'},
            }

            event = service.events().insert(calendarId=calendar_id, body=event).execute()

            return f"✅ Appointment booked (Calendar)\n{event.get('htmlLink')}"

        except Exception as e:
            return f"⚠️ Calendar error: {str(e)}"

    return "(SIMULATED) Calendar booking"


# =========================
# 🔹 MAIN DOCTOR BOOKING
# =========================
def book_doctor(name, extra: Optional[Dict] = None):

    if extra is None:
        extra = {}

    date = extra.get("date") or datetime.utcnow().strftime('%Y-%m-%d')
    time_str = extra.get("time") or "10:00"

    sa_file = os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE")

    # ✅ Safe calendar check
    if sa_file and os.path.exists(sa_file):
        return book_doctor_calendar(name, date, time_str)

    # fallback form
    return book_service(name, "Doctor Appointment", extra)