import pandas as pd
from department_classification import predict_department

# Load dataset
df = pd.read_csv("complaints.csv")



# Predict department using complaint text
df["Predicted_Department"] = df["Translated_Complaint"].apply(predict_department)

# Save results
df.to_csv("department_predictions.csv", index=False)

print("Department predictions completed")
print("Saved file: department_predictions.csv")
