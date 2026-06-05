from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

presentation_urls = [
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6163",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6164",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6167",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6165",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6166",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6168",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6170",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6172",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6662",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6663",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6664",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6665",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6666",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6667",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6737",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6738",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6740",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6742",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6743",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/6744",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/4274",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/4275",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/4276",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/4277",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/4278",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/4279",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/4280",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/4281",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/4282",
    "https://cattendee.abstractsonline.com/meeting/21276/presentation/4283"
]

rows = []

driver = webdriver.Chrome()

for url in presentation_urls:
    driver.get(url)
    time.sleep(5)

    text = driver.find_element(By.TAG_NAME, "body").text
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    title = "Unknown"
    for line in lines:
        if (
            len(line) > 20
            and "Home" not in line
            and "Education Program" not in line
            and "Engagement Events" not in line
            and "Press Alt" not in line
            and "technical support" not in line
        ):
            title = line
            break

    author_affiliation_text = ""
    for line in lines:
        if "University" in line or "Hospital" in line or "Medical" in line:
            author_affiliation_text = line
            break

    rows.append({
        "conference_name": "ACS Clinical Congress 2026",
        "source_url": url,
        "presentation_title": title,
        "authors_affiliations_raw": author_affiliation_text,
        "therapeutic_area": "Endocrinology",
        "mapping_method": "inferred",
        "confidence": "high"
    })

    print("Scraped:", url)

driver.quit()

df = pd.DataFrame(rows)
df.to_csv("data/raw_presentations.csv", index=False)

print(df)
print("Saved to data/raw_presentations.csv")