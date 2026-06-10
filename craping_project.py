import pandas as pd
import requests
from bs4 import BeautifulSoup

# Step 1: Target a highly stable public page containing Indian corporate data
url = "https://en.wikipedia.org/wiki/List_of_largest_companies_in_India"

# Standard headers to maintain clean browser-like requests
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

print("Connecting to public dataset server...")
response = requests.get(url, headers=headers)

# Check if connection is successful
if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    companies_data = []

    # Step 2: Locate the standard data table on the page
    # Wikipedia structures its primary data inside 'wikitable' classes
    table = soup.find("table", class_="wikitable")

    if table:
        # Extract all table rows
        rows = table.find_all("tr")

        # Loop through rows, skipping the header row (index 0)
        for row in rows[1:]:
            cells = row.find_all(["td", "th"])
            
            # Ensure the row contains the necessary columns for extraction
            if len(cells) >= 5:
                try:
                    # Extract Company Name, Industry, and Revenue
                    company_name = cells[1].text.strip()
                    industry = cells[2].text.strip()
                    revenue_usd = cells[3].text.strip()
                    headquarters = cells[5].text.strip()

                    # Clean up any trailing Wikipedia citation brackets like [1] or [Note]
                    company_name = company_name.split("[")[0].strip()
                    revenue_usd = revenue_usd.split("[")[0].strip()
                    headquarters = headquarters.split("[")[0].strip()

                    # Append structured data items into our list
                    companies_data.append({
                        "Company Name": company_name,
                        "Industry": industry,
                        "Revenue (USD Billions)": revenue_usd,
                        "Headquarters": headquarters
                    })
                except Exception:
                    continue

    # Step 3: Compile data and export to a structured CSV dataset
    if companies_data:
        df = pd.DataFrame(companies_data)
        df.to_csv("Top_Indian_Companies_Dataset.csv", index=False)
        print(f"\nSuccess! Extracted data for {len(df)} major Indian companies.")
        print("Dataset successfully saved as: Top_Indian_Companies_Dataset.csv")
    else:
        print("\nError parsing the table layout elements.")

else:
    print(f"\nConnection blocked or failed. Status code: {response.status_code}")