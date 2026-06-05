import pandas as pd

df = pd.read_csv("data/raw_presentations.csv")

# Rename
df["authors"] = df["authors_affiliations_raw"]

# Simple therapeutic area mapping
def map_area(text):

    text = str(text).lower()

    if any(word in text for word in [
        "endocrine",
        "thyroid",
        "adrenal",
        "cortisol"
    ]):
        return "Endocrinology"

    if any(word in text for word in [
        "cancer",
        "tumor",
        "oncology"
    ]):
        return "Oncology"

    return "Other"

df["therapeutic_area"] = (
    df["authors"]
    .apply(map_area)
)

df["mapping_method"] = "inferred"
df["confidence"] = "medium"

df.to_csv(
    "data/final_dataset.csv",
    index=False
)

print("Done")