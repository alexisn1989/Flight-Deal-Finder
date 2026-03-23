✈️ Flight Deal Finder
A Python automation project that monitors flight prices from Norfolk, Virginia
and sends email alerts when prices drop below your target thresholds.
📋 About
This project checks real time flight prices using the SerpAPI Google Flights
integration. It compares current prices against your lowest recorded prices
and automatically sends email notifications when deals are found. Your price
history is saved automatically to CSV so thresholds update over time.
✨ Features

✈️ Real time flight price checking via SerpAPI
📧 Automatic email alerts when deals found
💾 Price history saved to CSV automatically
🔄 Updates lowest price when better deal found
🛡️ Secure credential handling with environment variables
⚡ Graceful error handling for API failures
🏖️ Origin set to Norfolk International (ORF) — Virginia Beach

🖥️ Example Output
==================================================
Flight Deal Finder
Origin: Norfolk, VA (ORF)
Date: 2026-03-22
==================================================

Destinations loaded:
   city    iataCode  lowestPrice
0  Paris   CDG       500
1  Tokyo   TYO       800
2  London  LON       300

Searching for flight deals...

Checking flights to Paris (CDG)...
Current price:    $312
Lowest recorded:  $500
DEAL FOUND for Paris!
Alert email sent for Paris!
Updated lowest price for Paris to $312
---

Search complete!
Deals found: 1
🛠️ Built With

Python 3
Requests library — API calls
Pandas — CSV data management
SerpAPI — Google Flights data
smtplib — Email notifications
python-dotenv — Secure credentials

🚀 How to Run

Make sure Python is installed
Install required libraries:

pip install requests pandas python-dotenv

Clone this repository:

git clone https://github.com/alexisn1989/flight-deal-finder

Create .env file with your credentials:

MY_EMAIL=your_gmail
MY_PASSWORD=your_gmail_app_password
SERPAPI_KEY=your_serpapi_key

Run the program:

python main.py
📁 Project Structure
flight-deal-finder/
├── main.py           ← main program
├── destinations.csv  ← generated automatically
├── .env              ← credentials (never push to GitHub!)
└── .gitignore        ← protects sensitive files
🔑 API Setup
SerpAPI:

Sign up free at serpapi.com
Copy your API key
Add to .env as SERPAPI_KEY
Free tier includes 100 searches/month

Gmail App Password:

Go to myaccount.google.com
Security → Enable 2 Step Verification
Search App Passwords
Create password named Python
Copy 16 character code to .env

📦 Requirements
requests
pandas
python-dotenv
smtplib (built into Python)
🎯 Destinations Tracked
CityAirport CodeDefault ThresholdParisCDG$500TokyoTYO$800LondonLON$300CancunCUN$400RomeFCO$600
Add your own destinations by editing destinations.csv!
💡 What I Learned

Integrating real time flight price APIs
Automating email notifications with smtplib
Managing persistent data with Pandas CSV
Error handling for API failures
Environment variables for credential security
Building practical automation tools
Date handling with datetime and timedelta
Structuring code with functions and main()

👨‍💻 Author
Alexi — Aspiring Python Developer
Currently completing Angela Yu's 100 Days of Code bootcamp
📍 Virginia Beach, VA | Open to remote opportunities
🔗 LinkedIn: your-linkedin-url
🐙 GitHub: github.com/alexisn1989
