import requests
from bs4 import BeautifulSoup

url = "https://www.hicentral.com/hawaii-mortgage-rates.php"
print("Retrieving", url)

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table")

rows = table.find_all("tr")

# List to store bank names
banks = [
    "American Savings Bank",
    "Bank of Hawaii",
    "Central Pacific Bank",
    "Finance Factors",
    "First Hawaiian Bank",
    "Imperial Mortgage LLC"
]

current_bank = ""

for row in rows:
    cells = row.find_all(["td", "th"])
    values = [cell.get_text(" ", strip=True) for cell in cells]


    for bank in banks:
        if any(bank in value for value in values):
            current_bank = bank

    for i, value in enumerate(values):
        if "Fixed" in value or "ARM" in value:

            print("Bank:", current_bank)
            print("Loan Type:", value)
            print("Interest Rate:", values[i + 1])
            print("Points:", values[i + 2])
            print("APR:", values[i + 3])
            print()
