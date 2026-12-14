
import requests
from bs4 import BeautifulSoup

from database import CountryDatabaseManager


URL = "https://www.scrapethissite.com/pages/simple/"
LIMIT = 20


def scrape_countries():

    print("Connecting to website...")

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        URL,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    print("Website connected successfully!")

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    country_cards = soup.find_all(
        "div",
        class_="country"
    )

    countries = []

    for card in country_cards[:LIMIT]:

        name = card.find(
            "h3",
            class_="country-name"
        ).get_text(strip=True)

        capital = card.find(
            "span",
            class_="country-capital"
        ).get_text(strip=True)

        population = int(
            card.find(
                "span",
                class_="country-population"
            ).get_text(strip=True)
        )

        area = float(
            card.find(
                "span",
                class_="country-area"
            ).get_text(strip=True)
        )

        country = {
            "name": name,
            "capital": capital,
            "population": population,
            "area": area
        }

        countries.append(country)

    print(f"\nTotal countries scraped: {len(countries)}")

    return countries


def save_countries_to_database(countries):

    db = CountryDatabaseManager()

    for country in countries:

        db.upsert_country(country)

        print(
            f"Saved: {country['name']}"
        )

    print("\nAll countries saved successfully!")


if __name__ == "__main__":

    print("COUNTRY DATA SCRAPER STARTED")

    countries = scrape_countries()

    print("\n========== SCRAPED DATA ==========")

    for country in countries:
        print(country)

    if countries:
        save_countries_to_database(countries)

    print("\n========== SCRAPING COMPLETED ==========")
