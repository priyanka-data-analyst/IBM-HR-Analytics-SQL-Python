import pandas as pd

# 1. LOAD DATA
file_name = "cleaned_hr_data.csv"
df = pd.read_csv(file_name)

# 2. START THE SQL FILE
output_file = "perfect_upload.sql"

with open(output_file, "w") as f:
    f.write("USE HR_Analytics_DB;\n")

    # 3. GENERATE 'CREATE TABLE' AUTOMATICALLY
    # This ensures columns match perfectly
    f.write("DROP TABLE IF EXISTS Employee_Attrition;\n")
    f.write("CREATE TABLE Employee_Attrition (\n")

    # Loop through columns to determine data types
    cols = []
    for col in df.columns:
        # Check if it's a number (Integer)
        if pd.api.types.is_integer_dtype(df[col]):
            cols.append(f"    `{col}` INT")
        # Check if it's a decimal (Float)
        elif pd.api.types.is_float_dtype(df[col]):
            cols.append(f"    `{col}` DECIMAL(10,2)")
        # Otherwise, treat it as Text
        else:
            cols.append(f"    `{col}` VARCHAR(255)")

    f.write(",\n".join(cols))
    f.write("\n);\n\n")

    print("Generating SQL commands...")

    # 4. GENERATE 'INSERT' COMMANDS
    for index, row in df.iterrows():
        # Start the command
        sql = "INSERT INTO Employee_Attrition VALUES ("

        values = []
        for item in row:
            # If null/empty, write NULL
            if pd.isna(item):
                values.append("NULL")
            # If text, wrap in quotes
            elif isinstance(item, str):
                # Escape single quotes in names (e.g., O'Neil)
                clean_text = item.replace("'", "''")
                values.append(f"'{clean_text}'")
            # If number, write as is
            else:
                values.append(str(item))

        sql += ", ".join(values)
        sql += ");\n"
        f.write(sql)

print(f"Success! Created '{output_file}' with {len(df)} rows.")
print("This file contains the CREATE TABLE code AND the Data.")