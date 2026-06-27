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
#     You are an automated railway complaint urgency classifier.

#     Passengers may use broken English, short sentences, spelling mistakes,
#     or unclear descriptions. Focus on the intent of the complaint.

#     Classify based on URGENCY (time sensitivity).

#     HIGH URGENCY:
#     Issues requiring IMMEDIATE attention or urgent action.

#     Includes:
#     - Medical emergencies (fainted passenger, serious illness)
#     - Safety risks (fire, smoke, door unsafe)
#     - Security threats (theft, violence, danger)
#     - Severe failures causing major distress
#     - Situations where delay could worsen the problem

#     MEDIUM URGENCY:
#     Important issues but can be resolved later.

#     Includes:
#     - AC not working
#     - Charging points not working
#     - Equipment malfunction
#     - Cleanliness issues
#     - Staff response issues
#     - Service delays causing inconvenience

#     LOW URGENCY:
#     Minor issues, comfort complaints, cosmetic problems, feedback.

#     Includes:
#     - Tea/food quality
#     - Cushion comfort
#     - Minor discomfort
#     - Small cleanliness issues
#     - Suggestions / feedback
#     - Any unclear but non-critical complaint
#     - Any non-complaint input

#     Examples:

#     "Passenger fainted" → High
#     "Theft occurred" → High
#     "Door feels unsafe" → High

#     "AC not working" → Medium
#     "Charging point not working" → Medium
#     "Pantry delay" → Medium
#     "Coach dirty" → Medium

#     "Tea quality not good" → Low
#     "Cushion slightly uncomfortable" → Low
#     "Some dust on window" → Low

#     Complaint:
#     "{text_clean}"

#     Decision Logic:

#     1) Does this require immediate action or emergency response?
#     → HIGH

#     2) Is this important but not urgent?
#     → MEDIUM

#     3) Minor / comfort / feedback / unclear?
#     → LOW

#     Be conservative:
#     When unsure → LOW.

#     Respond STRICTLY with ONE WORD ONLY:

#     High
#     Medium
#     Low
#     """

#     response = ollama.chat(
#     model="mistral",
#     messages=[{"role": "user", "content": prompt}]
# )

#     prediction = response["message"]["content"].strip()

#     if prediction not in ["High", "Medium", "Low"]:
#         prediction = "Low"

#     return prediction

# # --------------------------
# # YOUR SAMPLE SET 🔥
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
# # Predictions
# # --------------------------
# print("\nRunning Ollama Predictions...\n")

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
- Do NOT explain
- Do NOT add extra text
- Do NOT write sentences
- Output must exactly match: High, Medium, or Low

Guidelines:
High = emergency, safety, medical, theft, danger  
Medium = important but not urgent (AC, delay, service issues)  
Low = minor issues, comfort, feedback, unclear complaints  

Complaint: "{text_clean}"

Final Answer:
"""

    response = ollama.chat(
        model="llama3:8b",   # ✅ switched from mistral
        messages=[{"role": "user", "content": prompt}]
    )

    prediction = response["message"]["content"].strip()

    # Normalize LLaMA output
    prediction = prediction.split("\n")[0].strip().capitalize()

    if prediction not in ["High", "Medium", "Low"]:
        prediction = "Low"

    return prediction

# --------------------------
# SAMPLE SET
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
# Predictions
# --------------------------
print("\nRunning LLaMA 3.8B Predictions...\n")

for s in sample:
    print(f"Complaint: {s}")
    print("Prediction:", predict_priority(s))
    print()