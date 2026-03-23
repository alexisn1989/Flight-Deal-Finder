import pandas
import smtplib
import os
import random
import time
import requests
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

# ==================== Credentials ====================
MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")
SERPAPI_KEY = os.environ.get("SERPAPI_KEY")
ORIGIN = "ORF"  # Norfolk International — Virginia Beach 🏖️

# ==================== Load Destinations ====================
def load_destinations():
    try:
        return pandas.read_csv("destinations.csv")
    except FileNotFoundError:
        print("Creating default destinations file...")
        destinations = pandas.DataFrame({
            "city": ["Paris", "Tokyo", "London", "Cancun", "Rome"],
            "iataCode": ["CDG", "TYO", "LON", "CUN", "FCO"],
            "lowestPrice": [500, 800, 300, 400, 600, 1500]
        })
        destinations.to_csv("destinations.csv", index=False)
        return destinations

# ==================== Get Flight Price ====================
def get_flight_price(origin, destination_iata):
    tomorrow = datetime.now() + timedelta(days=1)
    return_date = datetime.now() + timedelta(days=7)

    params = {
        "engine": "google_flights",
        "departure_id": origin,
        "arrival_id": destination_iata,
        "outbound_date": tomorrow.strftime("%Y-%m-%d"),
        "return_date": return_date.strftime("%Y-%m-%d"),
        "currency": "USD",
        "api_key": SERPAPI_KEY
    }

    try:
        response = requests.get(
            "https://serpapi.com/search",
            params=params
        )
        response.raise_for_status()
        data = response.json()

        if "best_flights" in data:
            return data["best_flights"][0]["price"]
        elif "other_flights" in data:
            return data["other_flights"][0]["price"]
        else:
            print(f"No flights found for {destination_iata}")
            return None

    except Exception as e:
        print(f"API error for {destination_iata}: {e}")
        return None

# ==================== Send Alert ====================
def send_alert(city, iata, price, lowest_price):
    savings = lowest_price - price
    outbound = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
    returns = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as connection:
            connection.login(MY_EMAIL, MY_PASSWORD)
            connection.sendmail(
                from_addr=MY_EMAIL,
                to_addrs=MY_EMAIL,
                msg=f"Subject: Low Price Alert to {city}!\n\n"
                    f"Only ${price} to fly from Norfolk to {city} ({iata})!\n"
                    f"That's ${savings} cheaper than our lowest recorded price!\n\n"
                    f"Travel dates:\n"
                    f"Outbound: {outbound}\n"
                    f"Return: {returns}\n\n"
                    f"Book now before price goes up!"
            )
        print(f"Alert email sent for {city}!")
    except Exception as e:
        print(f"Email error: {e}")

# ==================== Main Program ====================
def main():
    print("=" * 50)
    print("Flight Deal Finder")
    print(f"Origin: Norfolk, VA (ORF)")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d')}")
    print("=" * 50)

    destinations = load_destinations()
    print("\nDestinations loaded:")
    print(destinations)
    print("---\n")

    print("Searching for flight deals...\n")

    deals_found = 0

    for index, destination in destinations.iterrows():
        city = destination["city"]
        iata = destination["iataCode"]
        lowest_price = destination["lowestPrice"]

        print(f"Checking flights to {city} ({iata})...")

        if SERPAPI_KEY:
            current_price = get_flight_price(ORIGIN, iata)
        else:
            current_price = random.randint(200, 2000)
            print("Using simulated prices — add SERPAPI_KEY for real prices")

        if current_price is None:
            print(f"Skipping {city} — no price available")
            print("---")
            continue

        print(f"Current price:    ${current_price}")
        print(f"Lowest recorded:  ${lowest_price}")

        if current_price < lowest_price:
            print(f"DEAL FOUND for {city}!")
            send_alert(city, iata, current_price, lowest_price)
            deals_found += 1

            destinations.at[index, "lowestPrice"] = current_price
            destinations.to_csv("destinations.csv", index=False)
            print(f"Updated lowest price for {city} to ${current_price}")
        else:
            print(f"No deal today for {city}")

        print("---")
        time.sleep(2)

    print(f"\nSearch complete!")
    print(f"Deals found: {deals_found}")
    print(f"\nUpdated destinations:")
    print(destinations)

if __name__ == "__main__":
    main()
