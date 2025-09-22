# 🦷 Dental Clinic KPI Dashboard

An interactive dental performance dashboard built using **Streamlit**, with automated daily reporting via **Google Sheets** and **Zapier**. This project simulates clinic operations and showcases how AI tools and automation can support data-driven decision-making in a healthcare environment.

---

## 🚀 Features

- 📊 Visualizes clinic KPIs: patient volume, cancellations, revenue, and chair utilization
- 🔎 Rule-based insights detect operational inefficiencies
- 📁 Daily summary exported to **Google Sheets**
- ✉️ **Zapier** automation sends summary via email every day
- 🧪 Mock data generated using `Faker`

---

## 🖼️ Screenshots

### 📊 Streamlit Dashboard

![Streamlit App](screenshots/steamlit_dashboard.png)

---

### 📄 Google Sheet Summary

![Google Sheet](screenshots/google_sheets.png)

---

### ⚙️ Zapier Automation Setup

![Zapier](screenshots/zap.png)

---

### 📬 Daily Summary Email

![Email](screenshots/email.png)

---

## 🛠️ Tech Stack

- **Python** – Pandas, NumPy, Streamlit
- **Google Sheets API** – via `gspread`
- **Zapier** – daily scheduled automation
- **Faker** – for mock dental data

---

## 📂 Project Structure

├── app.py # Streamlit dashboard app
├── patients.csv # Mock patient data
├── dentists.csv # Mock dentist data
├── appointments.csv # Mock appointment data
├── requirements.txt # Python dependencies
├── README.md # This file
├── screenshots/ # All screenshots
│ ├── dashboard.png
│ ├── google_sheet_summary.png
│ ├── zapier_setup.png
│ └── daily_email.png
├── .gitignore # Ignore credentials and cache
└── google_credentials.json # ⚠️ Should be excluded from Git


---

## 📬 Automation Flow

1. **Streamlit App** writes KPI summary to a Google Sheet
2. **Zapier** (scheduled daily):
   - Reads latest rows from the sheet
   - Sends the summary via email to selected recipients

---

## 🧪 Try It Yourself

1. Clone this repo
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
Add your google_credentials.json file (not included for security)

Run the app:

streamlit run app.py