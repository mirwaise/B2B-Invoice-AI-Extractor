import PyPDF2
from google import genai
import json
import csv
import os

# 1. THE MASTER KEY (Paste your working key here!)
client = genai.Client(api_key="API_KEY_HERE")

# 2. READ THE DOCUMENT
print("Reading the PDF...")
try:
    with open('invoice.pdf', 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        raw_text = reader.pages[0].extract_text()
except FileNotFoundError:
    print("ERROR: I cannot find 'invoice.pdf'. Did you name the file correctly?")
    exit()

# 3. THE EXTRACTION PROMPT
print("Analyzing data with AI...")
prompt = f"""
You are an expert financial assistant. Extract this data from the invoice text.
Return it STRICTLY as a JSON object. No markdown, no extra words.

- "VendorName" (The company sending the bill)
- "OrderNumber" (The unique Order ID or Receipt Number)
- "InvoiceDate" (The exact date and time of the order)
- "TotalAmount" (The final number only)
- "TaxAmount" (Look for GST, VAT, or Tax. Return the number only)
- "Currency" (e.g. INR, USD)

Here is the text:
{raw_text}
"""

# 4. GENERATE AND SAVE
try:
    # Using the exact model we proved is active
    response = client.models.generate_content(
        model='gemini-2.5-flash-lite',
        contents=prompt
    )

    # Clean the JSON
    clean_json_str = response.text.replace('```json', '').replace('```', '').strip()
    data = json.loads(clean_json_str)

    # Save to Excel (CSV)
    file_exists = os.path.isfile('database.csv')
    with open('database.csv', 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=data.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(data)

    print("\n--- INVOICE EXTRACTED ---")
    print(f"Vendor:       {data.get('VendorName')}")
    print(f"Order No:     {data.get('OrderNumber')}")
    print(f"Date:         {data.get('InvoiceDate')}")
    print(f"GST/Tax:      {data.get('TaxAmount')} {data.get('Currency')}")
    print(f"Total Amount: {data.get('TotalAmount')} {data.get('Currency')}")
    print("-------------------------")
    print("Data saved to database.csv. Ready for accounting.")

except Exception as e:
    print(f"\n--- MISSION FAILED ---")
    print(e)

   