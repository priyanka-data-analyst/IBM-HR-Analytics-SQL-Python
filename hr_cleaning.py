import pandas as pd

# 1. LOAD DATA
# Update this filename if yours is different
file_path = "WA_Fn-UseC_-HR-Employee-Attrition.csv"
print("Loading HR Data...")
df = pd.read_csv(file_path)

# 2. DATA CLEANING & ENCODING

# Convert Target 'Attrition' to Numbers (Yes=1, No=0)
# This allows us to calculate "Average Attrition Rate" later
df['Attrition_Flag'] = df['Attrition'].apply(lambda x: 1 if x == 'Yes' else 0)

# Create Age Groups (Better for visualization)
def classify_age(age):
    if age < 30: return "Young Adult"
    elif age < 45: return "Middle Aged"
    else: return "Senior"

df['Age_Group'] = df['Age'].apply(classify_age)

# Create Tenure Groups (Years at Company)
def classify_tenure(years):
    if years < 2: return "New Hire"
    elif years < 5: return "Established"
    else: return "Veteran"

df['Tenure_Group'] = df['YearsAtCompany'].apply(classify_tenure)

# Standardize Column Names (Remove spaces for SQL compatibility)
# Example: "Job Role" -> "JobRole" (Already good, but checking others)
df.columns = df.columns.str.replace(' ', '')

# 3. EXPORT CLEAN DATA
output_file = "cleaned_hr_data.csv"
df.to_csv(output_file, index=False)
print(f"Success! Cleaned data saved as: {output_file}")
print(f"Total Employees: {len(df)}")
print(f"Attrition Rate: {df['Attrition_Flag'].mean():.2%}")