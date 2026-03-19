# Automated B2B Invoice Data Extractor 🚀

## The Problem
Accounts Payable departments waste hundreds of hours manually typing invoice data into ERP systems like Tally. This causes human errors, leading to failed GST reconciliations and lost tax credits.

## The Solution
I built a Python-based automation engine that bypasses traditional, fragile OCR technology. It leverages a Multimodal Large Language Model (Gemini 2.5 Flash-Lite) to contextually read raw PDF invoices and instantly extract structured financial data into a standardized CSV format.

## Tech Stack
* **Language:** Python
* **AI/LLM:** Google Gemini API (`gemini-2.5-flash-lite`)
* **Libraries:** `PyPDF2`, `json`, `csv`, `os`

## How It Works
1. Ingests raw PDF financial documents.
2. Prompts the LLM to identify specific business entities (Vendor Name, Invoice Date, Total Amount, GST Amount, Order Number).
3. Cleans and parses the JSON response.
4. Appends the data continuously to a `database.csv` file for easy ERP import.

## Why This Matters
This script turns a 5-minute manual data entry task into a 3-second automated pipeline with zero template-dependency.
