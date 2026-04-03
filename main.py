import pandas as pd
import time
import os

from scraper import scrape_books
from preprocess import clean_text
from llm import analyze_text

def main():
    print("=" * 50)
    print("Hi, I’m Edith 🤖")
    print("Your AI-powered review analyzer.")
    print("=" * 50)

    # Ask user for URL
    url = input("Enter URL you want to scrape (or press Enter for default): ").strip()

    if not url:
        url = "http://books.toscrape.com"
        print(f"Using default URL: {url}")

    print("\n🔄 Starting pipeline...")

    # Step 1: Scrape
    data = scrape_books(url)
    print(f"✅ Scraped {len(data)} items")

    results = []

    # Ensure output folder exists
    os.makedirs("output", exist_ok=True)

    # Step 2: Process + LLM
    for i, item in enumerate(data[:20]):  # limit for testing
        print(f"Processing {i+1}/{len(data)}")

        clean = clean_text(item.get("title", ""))

        try:
            sentiment = analyze_text(
                f"Review: {clean}\nGive sentiment (Positive/Negative/Neutral) and short summary."
            )
        except Exception as e:
            sentiment = f"Error: {e}"

        results.append({
            "title": item.get("title", ""),
            "price": item.get("price", ""),
            "rating": item.get("rating", ""),
            "clean_text": clean,
            "sentiment": sentiment
        })

        time.sleep(0.5)

    # Step 3: Save
    df = pd.DataFrame(results)
    df.to_csv("output/results.csv", index=False)

    print("\n🎉 Done! Data saved in output/results.csv")

if __name__ == "__main__":
    main()