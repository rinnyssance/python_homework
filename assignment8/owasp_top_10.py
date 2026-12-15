from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep
import pandas as pd
import re

# Task 6: Scraping Structured Data

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

results = []

try:
    driver.get("https://owasp.org/www-project-top-ten/")
    sleep(2)

    # Navigate to the Top 10 documentation
    documentation = driver.find_element(
        By.XPATH, "//a[contains(@href, '2025')]"
    )

    driver.get(documentation.get_attribute("href"))
    sleep(2)

    # Locate links to security risk descriptions
    links = driver.find_elements(
        By.XPATH, "//a[@href]"
    )

    seen = set()

    for link in links:
        title = link.text.strip()
        url = link.get_attribute("href")

        match = re.match(r"A(0[1-9]|10)\b", title)

        if match and url:
            risk_number = match.group(1)

            if risk_number not in seen:
                results.append({
                    "Title": title,
                    "Link": url
                })

                seen.add(risk_number)

finally:
    input("Press Enter to close the browser...")
    driver.quit()

# Convert results to a DataFrame
df = pd.DataFrame(results, columns=["Title", "Link"])

print(df.to_string(index=False))
print("\nTotal risks found:", len(df))

# Verify all ten risks were collected
assert len(df) == 10, "Expected ten security risks."

# Export results
df.to_csv("owasp_top_10.csv", index=False)

print("CSV saved successfully.")