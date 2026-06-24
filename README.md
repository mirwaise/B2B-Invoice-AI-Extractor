<div align="center">
  <h1>🚀 B2B Invoice AI Extractor</h1>
  <p><b>Automated Financial Data Extraction Pipeline Powered by Multimodal LLM Architecture</b></p>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Gemini_AI-8E75B2?style=for-the-badge&logo=google&logoColor=white" alt="Gemini AI" />
  <img src="https://img.shields.io/badge/B2B-Automation-success?style=for-the-badge" alt="B2B Automation" />
</div>

<br/>

---

### 💼 Commercial Business Problem
Accounts Payable (AP) departments lose significant operational velocity and incur massive financial overhead by manually logging invoice fields into legacy ERP registries like Tally. Manual typing errors lead to compounding mismatches during **GST reconciliations**, directly resulting in lost or forfeited input tax credits.

### 🧠 The Engineering Solution
An asynchronous, generative AI document pipeline that bypasses highly fragile, template-bound optical character recognition (OCR) setups. By utilizing multimodal foundational reasoning, the engine reviews raw PDFs contextually, performing structural data isolation and deterministic extraction instantaneously.

---

## ✨ System Capabilities
* **Template-Agnostic Parsing:** Employs multimodal token processing to read diverse document structures without explicit bounding-box definitions—ensuring zero breakdown when vendor invoice layouts change.
* **Deterministic Property Targeting:** Safely isolates and maps key accounting fields: `Vendor Name`, `Order ID`, `Line-Item Generation Dates`, `Tax/GST Breakdowns`, and `Net Total Amounts`.
* **Downstream ERP Integration:** Programmatically structures raw JSON inference strings into unified, normalized append-ready layouts inside a `database.csv` storage registry for immediate integration into enterprise accounting platforms.
* **Dynamic Exception Routing:** Contains an automated diagnostic configuration layer (`check_models.py`) designed to cross-reference active Google AI endpoints, mitigating integration breakage and handling model lifecycle updates cleanly.

---

## 🛠️ Infrastructure & Tech Stack
* **Language Core:** Python 3.x
* **Multimodal Engine:** Google Gemini API Native Run (`gemini-2.5-flash-lite`)
* **Document Ingestion Layer:** PyPDF2 Document Binary Normalization
* **Data Structuring Suites:** Native `json` Serialization & `csv` Persistence Engines

---

## 🚀 Data Extraction Engine In Action
When an unstructured vendor document is piped into the ingestion layout, data parsing proceeds autonomously. Real-time logging terminal stdout output maps as follows:

```text
[INFO] Initiating PDF binary ingestion stream...
[INFO] Executing context translation & structural analysis loop...

----------------------- INVOICE EXTRACTED -----------------------
Vendor Identity:  MOCO STUDIOS PRIVATE LIMITED
Purchase Order:   GPA.3353-4030-3420-74545
Execution Date:   Mar 12, 2026 10:25:04 PM GMT+5:30
Taxation Matrix:  4.58 INR
Gross Amount:     30.0 INR
-----------------------------------------------------------------
[SUCCESS] Target vector safely appended to database.csv. Ledger compilation complete.
