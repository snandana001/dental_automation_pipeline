import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import timedelta, datetime

fake = Faker()
Faker.seed(42)
random.seed(42)

# Config
NUM_PATIENTS = 500
NUM_DENTISTS = 10
NUM_APPOINTMENTS = 2000

# 1. Dentists Table
specialties = ['Orthodontics', 'Pediatric Dentistry', 'Cosmetic Dentistry', 'General Dentistry', 'Endodontics']

dentists = []
for i in range(1, NUM_DENTISTS + 1):
    dentists.append({
        "dentist_id": i,
        "name": fake.name(),
        "specialty": random.choice(specialties),
        "years_experience": random.randint(3, 20)
    })

dentists_df = pd.DataFrame(dentists)

# 2. Patients Table
patients = []
for i in range(1, NUM_PATIENTS + 1):
    patients.append({
        "patient_id": i,
        "name": fake.name(),
        "gender": random.choice(["Male", "Female"]),
        "age": random.randint(6, 75),
        "first_visit_date": fake.date_between(start_date='-3y', end_date='today'),
        "source": random.choice(["Google", "Instagram", "Referral", "Walk-in", "Facebook"]),
        "is_returning": random.choices([True, False], weights=[0.6, 0.4])[0]
    })

patients_df = pd.DataFrame(patients)

# 3. Treatments Table
treatment_types = [
    {"type": "Braces", "cost": 4000},
    {"type": "Cleaning", "cost": 300},
    {"type": "Whitening", "cost": 700},
    {"type": "Root Canal", "cost": 1500},
    {"type": "Filling", "cost": 250},
    {"type": "Crown", "cost": 1000},
    {"type": "Implant", "cost": 5000}
]

# 4. Appointments Table
appointments = []
start_date = datetime(2022, 1, 1)
end_date = datetime(2025, 9, 1)

for i in range(1, NUM_APPOINTMENTS + 1):
    appointment_date = fake.date_between(start_date=start_date, end_date=end_date)
    duration = random.choice([30, 45, 60, 90])
    treatment = random.choice(treatment_types)
    status = random.choices(["Completed", "Cancelled", "No-show"], weights=[0.85, 0.1, 0.05])[0]

    appointments.append({
        "appointment_id": i,
        "patient_id": random.randint(1, NUM_PATIENTS),
        "dentist_id": random.randint(1, NUM_DENTISTS),
        "appointment_date": appointment_date,
        "duration_minutes": duration,
        "treatment_type": treatment["type"],
        "treatment_cost": treatment["cost"],
        "status": status
    })

appointments_df = pd.DataFrame(appointments)

# Save to CSV
patients_df.to_csv("patients.csv", index=False)
dentists_df.to_csv("dentists.csv", index=False)
appointments_df.to_csv("appointments.csv", index=False)

print("✅ Mock dental clinic data generated and saved as CSV files!")
