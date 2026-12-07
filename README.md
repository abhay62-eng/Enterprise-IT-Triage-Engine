# Enterprise IT TRIAGE Engine

**Intelligent Multi-Format IT Ticket Classifier & Auto-Resolution System (Prototype Version)**

🚀 **Live App:** [https://enterprise-it-triage-enginegit-bt2s3a3ehz9cwyo6eajldc.streamlit.app/](https://enterprise-it-triage-enginegit-bt2s3a3ehz9cwyo6eajldc.streamlit.app/)

---

## 📌 Overview

Enterprise IT support teams often handle millions of incoming tickets each month across thousands of issue types—arriving as raw text, error screenshots, and server logs. Roughly **30%** of these tickets contain noisy text (typos, slang, incomplete sentences), and **10%** contain almost no text at all (e.g., *"see screenshot"*).

**Enterprise IT TRIAGE Engine** is a lightweight, high-speed prototype built to validate whether a low-resource machine learning pipeline can automatically classify noisy, multi-format IT tickets and recommend instant resolutions in **under 2 seconds** with **≥ 80% accuracy**.

> **Note:** This is a Proof-of-Concept (PoC) developed on an **8GB RAM laptop (no GPU)** using a synthetic dataset of 4,500 tickets and a Streamlit interface to validate the core pipeline before full-scale production deployment.

---

## ✨ Key Features

* **Multi-Format Ticket Ingestion:**
  * **Text / Noisy Tickets:** Cleans and classifies raw messages containing typos, slang, or urgency markers.
  * **Screenshot Upload (PNG/JPG):** Supports OCR text extraction (`pytesseract`) alongside a fallback placeholder token (`screenshot_or_empty_ticket`) for empty/image-only tickets.
  * **Log File Parsing (`.log` / `.txt`):** Automatically extracts critical lines (`error`, `fail`, `exception`, `timeout`, `critical`) for classification.
  * **Batch CSV Processing:** Bulk classifies multiple tickets at once from a CSV containing a `ticket_text` column.
* **Sub-Millisecond Inference:** Powered by TF-IDF + Logistic Regression, achieving **~0.3 ms** average inference time per ticket (well below the 2,000 ms SLA).
* **Confidence-Based Auto-Resolution:** Automatically triggers a recommended fix when prediction confidence meets the threshold (default **80%**) or flags the ticket for **Tier-2 Human Escalation**.
* **Payload & Noise Transparency:** Displays cleaned text/extracted log payloads alongside latency metrics and confidence scores.

---

## 📊 Performance & SLA Validation

| Metric | Target SLA | Prototype Result | Status |
| :--- | :--- | :--- | :--- |
| **Validation Accuracy** | ≥ 80% | **~90%** | ✅ PASS |
| **Single-Ticket Latency** | < 2,000 ms (2s) | **~0.3 ms** (Max < 5 ms) | ✅ PASS |
| **Bulk Inference (900 tickets)** | Fast batching | **< 1 ms / ticket** | ✅ PASS |
| **Noisy Ticket Handling** | 30% noisy input | Handled via regex cleaning + bigrams | ✅ PASS |
| **Hardware Footprint** | Low-resource | Runs smoothly on **8GB RAM, no GPU** | ✅ PASS |

---

## 🗂️ Dataset Summary (`it_tickets_dataset.csv`)

Because large real-world enterprise ticket datasets are proprietary and exceed 8GB RAM constraints, a realistic synthetic dataset of **4,500 IT tickets** was generated via `generate_dataset.py`:

* **10 Issue Categories:** `Password Reset`, `Network Connectivity`, `VPN Issues`, `Email Issues`, `Software Installation`, `Hardware Failure`, `Access Request`, `Account Lockout`, `Printer Problems`, `Application Crash`
* **Controlled Noise (30%):** Simulated typos, lowercase text, missing words, and slang (e.g., *"please help!! vpn not connecting after passward change, timeout!!"*).
* **Screenshot-Only Cases (10%):** Minimal/empty descriptions paired with `has_screenshot=1`.
* **Train / Validation Split:** 80% Train (3,600 rows) / 20% Stratified Validation (900 rows).

---

## 🛠️ Tech Stack

* **Language:** Python 3.10
* **Machine Learning:** `scikit-learn` (`TfidfVectorizer` with `(1,2)` n-grams & `sublinear_tf=True` + `LogisticRegression`)
* **Data Processing & Serialization:** `pandas`, `numpy`, `regex`, `joblib`
* **UI & Visualization:** `Streamlit`, `matplotlib`
* **OCR / Image Support:** `Pillow`, `pytesseract`

---

## 📁 Repository Structure

```text
├── app.py                              # Streamlit web application (Text, Screenshot, Log, Batch CSV)
├── generate_dataset.py                 # Synthetic dataset generator (4,500 tickets)
├── it_tickets_dataset.csv              # Generated dataset with categories & solutions
├── IT_Ticket_Auto_Resolution.ipynb     # End-to-end training, evaluation & latency testing notebook
├── ticket_classifier_model.pkl         # Serialized model, solution map, classes & validation metrics
├── sample_bulk_tickets.csv             # Sample CSV file for testing batch classification
├── requirements.txt                    # Python dependencies
└── Enterprise_IT_TRIAGE_Engine_Report_.pdf  # Full project documentation & validation report
