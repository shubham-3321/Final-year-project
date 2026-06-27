🚆 RailMadad – AI Driven Complaint Management System

An intelligent Railway Complaint Management Portal built using Streamlit, Machine Learning, NLP, and Multimedia AI that automatically classifies complaints, assigns priority, detects departments, and provides real-time tracking and analytics.

📌 Project Overview

RailMadad AI Portal is a smart grievance redressal system designed for railway passengers.

The system allows users to:

Submit complaints via text, image, video, or PDF

Automatically detect complaint department

Predict complaint priority (High / Medium / Low)

Translate non-English complaints

Generate instant AI-based replies

Track complaint status

Provide admin dashboard with analytics & controls

This reduces manual effort and improves emergency response efficiency.

🎯 Key Features

✔️ AI-based Priority Prediction
✔️ Department Classification
✔️ Image & Video Complaint Analysis
✔️ Automatic Translation to English
✔️ Rule-Based Emergency Override
✔️ Unique Complaint Number Generation
✔️ Complaint Tracking System
✔️ Admin Dashboard with Analytics
✔️ Complaint Status Update (Resolved / In Progress)
✔️ Suggestions Management System
✔️ Train-wise Complaint Analysis
✔️ Priority & Department Statistics

🧠 AI Modules Used

Your project integrates multiple intelligent modules:

1️⃣ Priority Classification

Function: predict_priority()

Uses sentiment/urgency classification

Enhanced with rule-based override (fix_priority())

⚡ High-priority keywords (e.g., assault, fire, emergency, unconscious) automatically override model prediction.

2️⃣ Department Classification

Function: predict_department()

Automatically assigns department such as:

Security

Medical Assistance

Electrical Equipment

Catering

Coach Cleanliness

Staff Behaviour

Water Availability

Maintenance

3️⃣ Multimedia Complaint Handling
🖼️ Image Classification

classify_image()

Extracts caption from complaint image

🎥 Video Classification

classify_video()

Extracts context from uploaded video

📄 PDF Text Extraction

Uses PyPDF2

Extracts complaint text automatically

4️⃣ Language Translation

translate_to_english()

Automatically detects non-English text

Translates before AI processing

🏗️ System Architecture

User submits complaint (Text / Image / Video / PDF)

Extract complaint content

Translate if required

Predict priority using ML model

Apply rule-based priority override

Predict department

Generate auto-reply

Save complaint in CSV

Allow tracking & admin management

🛠️ Technologies Used
Frontend

Streamlit

Streamlit Option Menu

Custom CSS Styling

Backend

Python

Data Processing

Pandas

NumPy

Machine Learning / AI

Custom ML Models

NLP Processing

Rule-Based Classification

Visualization

Plotly Express

Interactive Bar Charts

Pie Charts

Line Graphs

📊 Admin Dashboard Features

The Admin Panel includes:

Secure Login

View All Complaints

Delete Selected Complaints

Delete All Complaints

Update Complaint Status

Train-wise Complaint Analysis

Category-wise Analysis

Trend Analysis (Date-wise)

Priority Distribution Chart

Department Distribution Chart

Suggestions Management

📈 Analytics Implemented
🚆 Train-wise Complaint Count

Bar chart showing complaints per train number.

📊 Priority Distribution

High / Medium / Low complaint breakdown.

🏢 Department Distribution

Bar chart + Pie chart visualization.

📅 Date-wise Trend

Line chart showing complaint trends.

📁 Project Structure
RailMadad-AI-Portal/
│
├── models/
│   ├── sentimentclassification.py
│   ├── department_classification.py
│   ├── image_classifier.py
│   ├── video_classifier.py
│   ├── translator.py
│
├── complaints.csv
├── suggestions.csv
├── app1.py
└── README.md
⚙️ Installation Guide

Step 3: Install Dependencies
pip install -r requirements.txt
Step 4: Run Application
streamlit run app.py
🔐 Admin Credentials (Default)
Username: admin
Password: admin123

(⚠️ Change credentials before production deployment)

📊 Data Storage

Complaints stored in: complaints.csv

Suggestions stored in: suggestions.csv

🔮 Future Enhancements

Database Integration (MySQL / PostgreSQL)

Email / SMS Notification System

Cloud Deployment (AWS / Azure)

User Authentication System

Real-time Railway API Integration

Deep Learning based complaint classification

Mobile App Version

👨‍💻 Author

Shubham Chavan
Aryan Gunaware
Yash Patole
Manish Sutar


📜 License

This project is developed for academic and research purposes.