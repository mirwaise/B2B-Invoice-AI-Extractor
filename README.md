<div align="center">
  <h1>🚀 B2B Invoice AI Extractor</h1>
  <p><b>Automated Financial Data Pipeline powered by Multimodal AI</b></p>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Gemini_AI-8E75B2?style=for-the-badge&logo=google&logoColor=white" alt="Gemini AI" />
  <img src="https://img.shields.io/badge/B2B-Automation-success?style=for-the-badge" alt="B2B Automation" />
</div>

<br/>

> **The Problem:** Accounts Payable departments waste hundreds of hours manually typing invoice data into ERP systems like Tally. This causes human errors, leading to failed GST reconciliations and lost tax credits.
>
> **The Solution:** A generative AI pipeline that bypasses fragile, template-based OCR technology. It reads raw PDFs contextually and extracts structured financial data instantly.

## ✨ Key Features
- **No OCR Templates Required:** Uses Multimodal LLMs to read documents like a human, meaning the pipeline never breaks when a vendor changes their invoice design.
- **Precision Extraction:** Accurately targets Vendor Names, Order IDs, Dates, GST/Tax, and Total Amounts.
- **ERP-Ready Output:** Automatically parses the AI JSON response and appends it to a clean `database.csv`, ready for instant import into accounting software.
- **Dynamic API Handling:** Includes a built-in diagnostic script (`check_models.py`) to verify active LLM models and handle deprecations dynamically.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **AI Engine:** Google Gemini API (`gemini-2.5-flash-lite`)
* **Core Libraries:** `PyPDF2` (Ingestion), `json` (Parsing), `csv` (Structuring)

## 🚀 The Engine in Action
When a raw PDF is dropped into the pipeline, it bypasses manual data entry entirely. Here is the actual terminal output:

```text
Reading the PDF...
Analyzing data with AI...

--- INVOICE EXTRACTED ---
Vendor:       MOCO STUDIOS PRIVATE LIMITED
Order No:     GPA.3353-4030-3420-74545
Date:         Mar 12, 2026 10:25:04 PM GMT+5:30
GST/Tax:      4.58 INR
Total Amount: 30.0 INR
-------------------------
Data saved to database.csv. Ready for accounting.
