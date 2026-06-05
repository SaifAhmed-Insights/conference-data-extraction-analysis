import pandas as pd

df = pd.read_csv("data/raw_presentations.csv")

# Rename column
df["authors"] = df["authors_affiliations_raw"]

# Simple affiliation extraction
def get_affiliation(text):
    keywords = [
        "University",
        "Hospital",
        "Medical",
        "Clinic",
        "Medicine"
    ]

    text = str(text)

    for word in keywords:
        if word in text:
            return text

    return ""

df["affiliation"] = df["authors_affiliations_raw"].apply(get_affiliation)

df.to_csv(
    "data/final_dataset.csv",
    index=False
)

print("Saved final_dataset.csv")