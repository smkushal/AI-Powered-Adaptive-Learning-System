import os
import pandas as pd

data_folder = 'app/data/datasets'
print("📁 Checking Excel files in datasets folder:")

files_to_check = [
    'math1.xlsx',
    'word_dataset1.xlsx', 
    'word_quiz1.xlsx',
    'sentences1.xlsx',
    'paragraphs1.xlsx'
]

for file_name in files_to_check:
    file_path = os.path.join(data_folder, file_name)
    if os.path.exists(file_path):
        print(f"✅ {file_name} - EXISTS")
        try:
            # Try to read the file
            df = pd.read_excel(file_path)
            print(f"   📊 Contains {len(df)} rows, {len(df.columns)} columns")
            print(f"   📋 Columns: {list(df.columns)}")
        except Exception as e:
            print(f"   ❌ Error reading: {e}")
    else:
        print(f"❌ {file_name} - NOT FOUND")