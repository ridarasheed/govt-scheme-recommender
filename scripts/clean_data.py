# scripts/clean_data.py

import pandas as pd
import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ─────────────────────────────────────────
# LOAD CSV
# ─────────────────────────────────────────
print("Loading CSV...")
df = pd.read_csv('data/schemes.csv', encoding='utf-8', low_memory=False)

print(f"Total rows loaded: {len(df)}")
print(f"Columns found: {list(df.columns)}")

# ─────────────────────────────────────────
# CLEAN DATA
# ─────────────────────────────────────────
print("\nCleaning data...")

# Fill empty text fields with empty string
text_columns = [
    'slug', 'scheme_name', 'short_title', 'level',
    'state', 'ministry', 'department', 'beneficiary_type',
    'target_beneficiaries', 'benefit_type', 'benefits',
    'eligibility', 'gender', 'caste', 'income_limit',
    'residence_type', 'categories', 'tags',
    'application_process', 'documents_required',
    'source_url', 'benefit_amount'
]

for col in text_columns:
    if col in df.columns:
        df[col] = df[col].fillna('').astype(str).str.strip()

# Fill boolean fields
bool_columns = ['differently_abled', 'bpl_category']
for col in bool_columns:
    if col in df.columns:
        df[col] = df[col].fillna(False)

# Fill integer fields
int_columns = ['age_min', 'age_max']
for col in int_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)

# ─────────────────────────────────────────
# REMOVE DUPLICATES
# ─────────────────────────────────────────
before = len(df)
df = df.drop_duplicates(subset=['slug'], keep='first')
after = len(df)
print(f"Duplicates removed: {before - after}")

# ─────────────────────────────────────────
# SAVE CLEANED CSV
# ─────────────────────────────────────────
df.to_csv('data/cleaned_schemes.csv', index=False, encoding='utf-8')
print(f"\n✅ Cleaned CSV saved!")
print(f"Total clean rows: {len(df)}")
print(f"Columns: {list(df.columns)}")