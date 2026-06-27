# import ollama

# CLASSES = [
#     "Coach - Maintenance/Facilities",
#     "Electrical Equipment",
#     "Medical Assistance",
#     "Catering / Vending Services",
#     "Water Availability",
#     "Punctuality",
#     "Security",
#     "Unreserved / Reserved Ticketing",
#     "Coach - Cleanliness",
#     "Staff Behaviour",
#     "Refund of Tickets",
#     "Booking/Reservation Issues",
#     "Platform Facilities",
#     "Lost & Found",
#     "Baggage Handling",
#     "Delay Information",
#     "Comfort/Seating",
#     "Sanitation",
#     "Ticketing Website/App",
#     "Other"
# ]

# def predict_department(text: str) -> str:
#     prompt = f"""
# You are a classifier. Pick exactly one category from the list below
# that best fits the passenger complaint.

# Categories:
# {", ".join(CLASSES)}

# Complaint: {text}

# Answer with the category only.
# """

#     response = ollama.chat(
#     model="mistral",
#     messages=[{"role": "user", "content": prompt}]
# )

#     prediction = response["message"]["content"].strip()

#     # Safety fallback (important for LLM stability)
#     if prediction not in CLASSES:
#         prediction = "Other"

#     return prediction

# if __name__ == "__main__":
#     sample = "My coach is filthy and there is no water in the restroom."
#     print("Complaint:", sample)
#     print("Predicted category:", predict_department(sample))


import ollama

CLASSES = [
    "Coach - Maintenance/Facilities",
    "Electrical Equipment",
    "Medical Assistance",
    "Catering / Vending Services",
    "Water Availability",
    "Punctuality",
    "Security",
    "Unreserved / Reserved Ticketing",
    "Coach - Cleanliness",
    "Staff Behaviour",
    "Refund of Tickets",
    "Booking/Reservation Issues",
    "Platform Facilities",
    "Lost & Found",
    "Baggage Handling",
    "Delay Information",
    "Comfort/Seating",
    "Sanitation",
    "Ticketing Website/App",
    "Other"
]

def predict_department(text: str) -> str:
    prompt = f"""
You are a strict classification system.

Your task:
- Choose ONLY ONE category from the list below
- DO NOT explain
- DO NOT add extra words
- Output must EXACTLY match one category

Categories:
{", ".join(CLASSES)}

Complaint: "{text}"

Final Answer:
"""

    response = ollama.chat(
        model="llama3:8b",   # ✅ switched from mistral
        messages=[{"role": "user", "content": prompt}]
    )

    prediction = response["message"]["content"].strip()

    # 🔒 Strong normalization for LLaMA
    prediction = prediction.split("\n")[0].strip()

    # Safety fallback
    if prediction not in CLASSES:
        prediction = "Other"

    return prediction


if __name__ == "__main__":
    sample = "My coach is filthy and there is no water in the restroom."
    print("Complaint:", sample)
    print("Predicted category:", predict_department(sample))
