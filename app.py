import streamlit as st
import pandas as pd
import numpy as np
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Load data
@st.cache_data
def load_data():
    patients = pd.read_csv("patients.csv")
    dentists = pd.read_csv("dentists.csv")
    appointments = pd.read_csv("appointments.csv", parse_dates=["appointment_date"])
    return patients, dentists, appointments

patients_df, dentists_df, appointments_df = load_data()

st.title("Dental Clinic Performance Dashboard")

# Filters
st.sidebar.header("Filters")
date_min = appointments_df["appointment_date"].min()
date_max = appointments_df["appointment_date"].max()
date_range = st.sidebar.date_input("Appointment Date Range", [date_min, date_max])

selected_dentists = st.sidebar.multiselect(
    "Select Dentists", options=dentists_df["name"], default=dentists_df["name"].tolist()
)

selected_treatments = st.sidebar.multiselect(
    "Select Treatments", options=appointments_df["treatment_type"].unique(), default=appointments_df["treatment_type"].unique()
)

# Filter data based on inputs
filtered_appointments = appointments_df[
    (appointments_df["appointment_date"] >= pd.to_datetime(date_range[0])) &
    (appointments_df["appointment_date"] <= pd.to_datetime(date_range[1])) &
    (appointments_df["dentist_id"].isin(dentists_df[dentists_df["name"].isin(selected_dentists)]["dentist_id"])) &
    (appointments_df["treatment_type"].isin(selected_treatments))
]

# KPIs
total_patients = filtered_appointments["patient_id"].nunique()
total_appointments = len(filtered_appointments)
completed_appointments = filtered_appointments[filtered_appointments["status"] == "Completed"].shape[0]
cancelled_appointments = filtered_appointments[filtered_appointments["status"] == "Cancelled"].shape[0]
no_show_appointments = filtered_appointments[filtered_appointments["status"] == "No-show"].shape[0]
total_revenue = filtered_appointments[filtered_appointments["status"] == "Completed"]["treatment_cost"].sum()

# Approximate chair utilization: sum of appointment durations / total available hours in period * num chairs (dentists)
date_diff_days = (pd.to_datetime(date_range[1]) - pd.to_datetime(date_range[0])).days + 1
# Assuming clinic open 8 hours/day per dentist
available_minutes = date_diff_days * 8 * len(selected_dentists) * 60  
used_minutes = filtered_appointments[filtered_appointments["status"] == "Completed"]["duration_minutes"].sum()
chair_utilization = (used_minutes / available_minutes) * 100 if available_minutes > 0 else 0

# Display KPIs
st.subheader("Key Performance Indicators")
col1, col2, col3 = st.columns(3)
col1.metric("Total Patients", total_patients)
col2.metric("Completed Appointments", completed_appointments)
col3.metric("Cancelled Appointments", cancelled_appointments)

col4, col5, col6 = st.columns(3)
col4.metric("No-show Appointments", no_show_appointments)
col5.metric("Total Revenue", f"${total_revenue:,.2f}")
col6.metric("Chair Utilization", f"{chair_utilization:.2f}%")

# Visualizations

st.subheader("Appointment Status Breakdown")
status_counts = filtered_appointments["status"].value_counts()
st.bar_chart(status_counts)

st.subheader("Revenue by Treatment Type")
revenue_by_treatment = filtered_appointments[filtered_appointments["status"] == "Completed"].groupby("treatment_type")["treatment_cost"].sum()
st.bar_chart(revenue_by_treatment)

st.subheader("Appointments Over Time")
appointments_over_time = filtered_appointments.groupby("appointment_date").size()
st.line_chart(appointments_over_time)

# Simple rule-based insights
st.subheader("Automated Insights")
insights = []

if cancelled_appointments / total_appointments > 0.1:
    insights.append("⚠️ High cancellation rate detected. Consider improving patient reminders or cancellation policies.")

if chair_utilization < 50:
    insights.append("📉 Chair utilization is below 50%. Explore opportunities to increase patient bookings.")

if total_revenue > 50000:
    insights.append("💰 Great revenue generation! Keep up the marketing efforts.")

if len(insights) == 0:
    insights.append("👍 All metrics look good for the selected period.")

for insight in insights:
    st.write(insight)
def upload_summary_to_google_sheets(summary_lines):
    # Setup Google Sheets API client
    scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
    creds = ServiceAccountCredentials.from_json_keyfile_name('google_credentials.json', scope)
    client = gspread.authorize(creds)

    # Open your Google Sheet (make sure the sheet exists and shared with your service account email)
    sheet = client.open("dental_clinic_summary").sheet1

    # Clear old data before upload (optional)
    sheet.clear()

    # Add a header with current date/time
    from datetime import datetime
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sheet.append_row([f"Dental Clinic KPI Summary - {now_str}"])

    # Append each summary line
    for line in summary_lines:
        sheet.append_row([line])

# Build summary lines (this can be after your existing insights code)

summary_lines = [
    f"Total Patients: {total_patients}",
    f"Completed Appointments: {completed_appointments}",
    f"Cancelled Appointments: {cancelled_appointments}",
    f"No-show Appointments: {no_show_appointments}",
    f"Total Revenue: ${total_revenue:,.2f}",
    f"Chair Utilization: {chair_utilization:.2f}%",
]

summary_lines += insights  # Add your generated insights at the end

# Add upload button in Streamlit
if st.button("📤 Upload Summary to Google Sheets"):
    try:
        upload_summary_to_google_sheets(summary_lines)
        st.success("✅ Summary uploaded successfully to Google Sheets!")
    except Exception as e:
        st.error(f"❌ Failed to upload summary: {e}")