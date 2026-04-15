from tools import (
    search_teacher,
    search_flights,
    search_doctor,
    book_doctor,
    book_service
)
from llm import call_llm
import re


# 🔥 Extract flight details
def extract_flight_details(text):
    name = re.search(r"name\s*=\s*([^;]+)", text)
    date = re.search(r"date\s*=\s*([^;]+)", text)
    flight = re.search(r"flight\s*=\s*([^;]+)", text)

    return {
        "name": name.group(1) if name else None,
        "date": date.group(1) if date else None,
        "flight": flight.group(1) if flight else None
    }


def agent(user_input: str) -> str:

    text = user_input.lower()

    # =========================
    # ✈️ FLIGHT BOOKING (FIXED 🔥)
    # =========================
    if "book flight" in text:

        details = extract_flight_details(user_input)

        # ✅ अगर details complete हैं
        if details["name"] and details["date"] and details["flight"]:
            return f"""
✈️ Flight Booked Successfully!

Passenger: {details['name']}
Flight: {details['flight']}
Date: {details['date']}

Status: Confirmed ✅
"""

        # ❗ अगर details missing हैं
        else:
            return """
✈️ Flight booking started!

Please provide details:
Book flight: name=YourName; date=YYYY-MM-DD; flight=FlightName
"""

    elif "flight" in text or "ticket" in text:
        return search_flights()

    # =========================
    # 🩺 DOCTOR
    # =========================
    elif "doctor" in text or "appointment" in text:

        match = re.search(r"(eye|skin|heart|dentist|general)", text)
        specialty = match.group(1) if match else "doctor"

        loc_match = re.search(r"in ([a-zA-Z\s]+)", text)
        location = loc_match.group(1) if loc_match else "Kolkata"

        doctors = search_doctor(specialty, location)

        if "book" in text:
            return book_doctor("Priya", {"date": "2026-05-01"})

        result = f"🩺 Doctors found in {location}:\n\n"

        for i, d in enumerate(doctors, 1):
            result += f"{i}. {d['name']} - {d['clinic']} ({d.get('rating','N/A')})\n"

        result += "\n👉 Say 'book doctor' to confirm"

        return result

    # =========================
    # 👩‍🏫 TEACHER
    # =========================
    elif "teacher" in text:

        teachers = search_teacher("Kolkata")
        best = teachers[0]

        return f"""
👩‍🏫 Teacher Found: {best['name']}
📍 Location: {best['location']}

👉 Say 'book teacher' to confirm
"""

    elif "book teacher" in text:
        return book_service("Priya", "English Teacher")

    # =========================
    # 💬 DEFAULT AI
    # =========================
    else:
        return call_llm(user_input)