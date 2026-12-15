from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import json

# Task 3: Extract book information

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

results = []

try:
    # Open the bookstore website
    driver.get("https://books.toscrape.com/")

    # Find all book listings
    books = driver.find_elements(
        By.CSS_SELECTOR, "article.product_pod"
    )

    print("Books found:", len(books))

    # Extract information from each book
    for book in books:

        title = book.find_element(
            By.CSS_SELECTOR, "h3 a"
        ).get_attribute("title")

        price = book.find_element(
            By.CSS_SELECTOR, ".price_color"
        ).text

        rating_class = book.find_element(
            By.CSS_SELECTOR, ".star-rating"
        ).get_attribute("class")

        rating = rating_class.split()[-1]

        # Store each book as a dictionary
        results.append({
            "Title": title,
            "Price": price,
            "Rating": rating
        })

finally:
    driver.quit()

# Convert the collected data into a DataFrame
df = pd.DataFrame(results)

print(df.to_string(index=False))

# Task 4: Write out the data

# Export the DataFrame to CSV
df.to_csv("get_books.csv", index=False)

# Export the results list to JSON
with open("get_books.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4, ensure_ascii=False)

print("CSV and JSON files saved successfully.")