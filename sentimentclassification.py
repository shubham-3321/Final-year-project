# import re
# import ollama

# # --------------------------
# # Clean text
# # --------------------------
# def clean_text(text):
#     text = text.lower()
#     text = re.sub(r'[^a-z\s]', '', text)
#     return text.strip()


# # --------------------------
# # Predict priority (LLM ONLY)
# # --------------------------
# def predict_priority(text):

#     text_clean = clean_text(text)

#     if len(text_clean) < 3:
#         return "Low"

#     prompt = f"""
# You are an automated railway complaint urgency classifier.

# Passengers may use broken English, short sentences, spelling mistakes,
# or unclear descriptions. Focus on the intent of the complaint.

# Classify based on URGENCY (time sensitivity).

# HIGH URGENCY:
# - Medical emergencies (fainted passenger, serious illness)
# - Safety risks (fire, smoke, unsafe door)
# - Security threats (theft, violence)
# - Severe failures causing major distress

# MEDIUM URGENCY:
# - AC not working
# - Charging points not working
# - Equipment malfunction
# - Cleanliness issues
# - Service delays causing inconvenience

# LOW URGENCY:
# - Food quality issues
# - Minor discomfort
# - Suggestions / feedback
# - Small issues

# Examples:
# Passenger fainted → High
# Theft occurred → High
# AC not working → Medium
# Coach dirty → Medium
# Tea quality not good → Low

# Complaint:
# {text_clean}

# Answer ONLY one word:
# High
# Medium
# Low
# """

#     try:
#         response = ollama.chat(
#             model="mistral",
#             messages=[{"role": "user", "content": prompt}]
#         )
#         prediction = response["message"]["content"].strip()

#     except Exception:
#         return "Low"   # fallback if model crashes

#     # --------------------------
#     # Normalize output
#     # --------------------------
#     prediction = prediction.lower()

#     if "high" in prediction:
#         return "High"
#     elif "medium" in prediction:
#         return "Medium"
#     else:
#         return "Low"


# # --------------------------
# # SAMPLE TEST
# # --------------------------
# sample = [
#     "The AC in my coach has completely stopped working at night.",
#     "The door in my coach is jammed and difficult to open.",
#     "The seat cushion is slightly uncomfortable for long journeys.",
#     "There is a total power failure in the coach, lights and fans are not working.",
#     "The charging points in my coach are not working.",
#     "One light bulb above my seat is flickering.",
#     "A passenger has fainted and needs immediate medical help.",
#     "A passenger feels dizzy and needs basic first aid.",
#     "Minor headache, requesting if staff has paracetamol.",
#     "The food served is spoiled and passengers are falling sick.",
#     "The pantry car is not serving tea or snacks on time.",
#     "The tea quality is not very good.",
#     "There is no drinking water available in the coach.",
#     "The water in the restroom tap is running very slow.",
#     "The water bottle supplied is not chilled.",
#     "The train is delayed by more than 5 hours without any announcement.",
#     "The train is running 45 minutes late.",
#     "Train was delayed by 10 minutes at departure.",
#     "A theft occurred inside the coach, urgent help needed.",
#     "Unauthorized people are entering the coach and disturbing passengers.",
#     "The coach door is left open at the station, feels unsafe.",
#     "My reserved seat has been forcibly occupied by another passenger.",
#     "Ticket counter staff is very slow and causing long queues.",
#     "Ticket printer at counter is not giving clear print.",
#     "The coach is extremely dirty with foul smell, needs urgent cleaning.",
#     "The floor of the coach has not been swept properly.",
#     "There is some dust on the window sill.",
#     "Staff is misbehaving with passengers, shouting and being rude.",
#     "The staff is not responding to passenger queries.",
#     "The staff was a little slow in service."
# ]

# # --------------------------
# # Run Predictions
# # --------------------------
# print("\nRunning Predictions...\n")

# for s in sample:
#     print(f"Complaint: {s}")
#     print("Prediction:", predict_priority(s))
#     print()

import re
import ollama

# --------------------------
# Clean text
# --------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text.strip()


# --------------------------
# Predict priority (LLM ONLY)
# --------------------------
def predict_priority(text):

    text_clean = clean_text(text)

    if len(text_clean) < 3:
        return "Low"

    prompt = f"""
You are a STRICT railway complaint urgency classifier.

IMPORTANT RULES:
- Output ONLY ONE WORD: High or Medium or Low
- DO NOT explain
- DO NOT add extra words or sentences
- DO NOT give reasoning
- Output must exactly match: High, Medium, or Low

Classify based on urgency:

HIGH:
medical emergency, theft, danger, unsafe condition, serious risk

MEDIUM:
AC not working, delay, cleanliness, service issues, equipment problems

LOW:
minor issues, comfort complaints, food quality, suggestions, unclear input

Examples:
Passenger fainted → High
Theft occurred → High
AC not working → Medium
Coach dirty → Medium
Tea quality bad → Low

Complaint:
{text_clean}

Final Answer:
"""

    try:
        response = ollama.chat(
            model="llama3:8b",   # ✅ changed here
            messages=[{"role": "user", "content": prompt}]
        )
        prediction = response["message"]["content"].strip()

    except Exception:
        return "Low"   # fallback if model crashes

    # --------------------------
    # Normalize output
    # --------------------------
    prediction = prediction.lower()

    if "high" in prediction:
        return "High"
    elif "medium" in prediction:
        return "Medium"
    else:
        return "Low"


# --------------------------
# SAMPLE TEST
# --------------------------
sample = [
    "The AC in my coach has completely stopped working at night.",
    "The door in my coach is jammed and difficult to open.",
    "The seat cushion is slightly uncomfortable for long journeys.",
    "There is a total power failure in the coach, lights and fans are not working.",
    "The charging points in my coach are not working.",
    "One light bulb above my seat is flickering.",
    "A passenger has fainted and needs immediate medical help.",
    "A passenger feels dizzy and needs basic first aid.",
    "Minor headache, requesting if staff has paracetamol.",
    "The food served is spoiled and passengers are falling sick.",
    "The pantry car is not serving tea or snacks on time.",
    "The tea quality is not very good.",
    "There is no drinking water available in the coach.",
    "The water in the restroom tap is running very slow.",
    "The water bottle supplied is not chilled.",
    "The train is delayed by more than 5 hours without any announcement.",
    "The train is running 45 minutes late.",
    "Train was delayed by 10 minutes at departure.",
    "A theft occurred inside the coach, urgent help needed.",
    "Unauthorized people are entering the coach and disturbing passengers.",
    "The coach door is left open at the station, feels unsafe.",
    "My reserved seat has been forcibly occupied by another passenger.",
    "Ticket counter staff is very slow and causing long queues.",
    "Ticket printer at counter is not giving clear print.",
    "The coach is extremely dirty with foul smell, needs urgent cleaning.",
    "The floor of the coach has not been swept properly.",
    "There is some dust on the window sill.",
    "Staff is misbehaving with passengers, shouting and being rude.",
    "The staff is not responding to passenger queries.",
    "The staff was a little slow in service."
]

# --------------------------
# Run Predictions
# --------------------------
print("\nRunning Predictions...\n")

for s in sample:
    print(f"Complaint: {s}")
    print("Prediction:", predict_priority(s))
    print()