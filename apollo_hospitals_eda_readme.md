# Apollo Hospitals — Exploratory Data Analysis (EDA) Project

## Project Overview
This project presents an end-to-end **Exploratory Data Analysis (EDA)** of **Apollo Hospitals** appointment and doctor datasets using Python. The objective is to uncover operational trends, understand patient attendance and no-show behavior, evaluate reminder effectiveness, analyze financial performance, and provide actionable data-driven recommendations to improve hospital efficiency and patient satisfaction.

---

## Dataset Overview
The analysis combines two relational tables joined on `doctor_id` (retaining all **75,000** appointment records without data loss):

1. **`apollo_appointments_fact.csv` (75,000 rows × 52 columns)**
   * **Appointment Details:** `appointment_id`, `appointment_date`, `appointment_quarter`, `time_slot`, `booking_lead_days`, `booking_channel`, `appointment_type`, `appointment_status`, `no_show_flag`
   * **Patient & Engagement Info:** `patient_id`, `patient_age`, `age_group`, `patient_gender`, `patient_chronic_condition`, `apollo_member`, `membership_type`, `reminder_type`, `patient_prior_no_shows`, `visit_reason`
   * **Financial & Service Quality Metrics:** `consultation_fee`, `discount_pct`, `actual_fee_charged`, `insurance_coverage`, `insurance_provider`, `patient_out_of_pocket`, `revenue_realized`, `payment_mode`, `wait_time_minutes`, `consultation_duration_min`, `patient_satisfaction_score`, `doctor_utilization_pct`

2. **`apollo_doctors_dim.csv` (320 rows × 15 columns)**
   * **Doctor Attributes:** `doctor_id`, `doctor_name`, `specialty`, `qualification`, `experience_years`, `city`, `state`, `hospital_name`, `consultation_fee`, `rating`, `total_reviews`, `accepts_insurance`, `teleconsult_enabled`

* **Coverage:** 3 Years (2022–2024) | 15 Cities | 36 Hospitals | 14 Medical Specialties | 320 Doctors | 32,705 Unique Patients

---

## Tools & Libraries Used
* **Python 3**
* **Pandas & NumPy:** Data cleaning, merging, feature engineering, and aggregation
* **Matplotlib & Seaborn:** Data visualization and trend analysis
* **Jupyter Notebook:** Interactive development and documentation

---

## Key Analytical Findings & Business Insights

### 1. Appointment Volume & Channel Trends
* **Steady Demand:** Appointment volume grew slightly from **24,868** (2022) to **25,078** (2024), with **Q4 consistently recording the highest demand** across all three years.
* **Outcome Split:** **73.70%** (55,275) of appointments were completed, **15.45%** (11,584) were no-shows, **7.72%** (5,793) were cancelled, and **3.13%** (2,348) were scheduled.
* **Preferred Booking Channel:** The **Apollo App** drove the highest booking volume (**34,042** appointments), followed by the Website (**18,545**).

### 2. No-Show Behavior & Reminder Effectiveness
* **Specialty Risk:** **Psychiatry (24.52%)** and **Dermatology (21.25%)** recorded the highest no-show rates, whereas **Neurology (10.69%)** had the lowest.
* **Lead-Time Impact:** Appointments booked **15–30 days in advance** had a **20.03%** no-show rate compared to **14.93%** for **0–1 day** bookings.
* **Power of Multi-Channel Reminders:** Patients receiving **no reminders** had a **30.16%** no-show rate. Using **SMS + WhatsApp + Call** reduced the no-show rate to **11.41%** (an ~18.75 percentage point reduction).
* **Membership Loyalty:** Apollo Gold (**79.05%**) and Silver (**79.65%**) members demonstrated strong attendance rates.

### 3. Financial Performance & Revenue Impact
* **Total & Average Revenue:** Completed appointments generated **₹7,38,93,798** in realized revenue, averaging **₹1,336.84** per visit.
* **Revenue Lost to No-Shows:** The 11,584 missed appointments represent an estimated **₹1.84 Crore (₹1,83,63,700)** in lost consultation fee opportunities (~₹1,585 per missed visit).
* **Consultation Type & Experience:** **Home Visits** generated the highest average revenue (**₹1,960.05**), followed by In-Clinic (**₹1,299.83**) and Video Consults (**₹1,097.70**). Doctors with **20+ years of experience** charged an average of **₹1,838.60** vs. **₹1,321.57** for doctors with 0–5 years.

### 4. Operational Efficiency & Service Quality
* **Doctor Utilization:** Average utilization remained balanced across specialties, ranging from **76.18% (Psychiatry)** to **77.26% (Gastroenterology)**.
* **Consistent Wait Times:** Average patient wait time was **11.55 minutes** across Morning, Afternoon, and Evening slots.
* **Duration vs. Satisfaction:** Consultation duration showed near-zero correlation (`r = -0.0035`) with patient satisfaction, indicating that service quality matters more than visit length.

---

## Actionable Business Recommendations
1. **Expand Multi-Channel Reminders:** Roll out automated **SMS + WhatsApp + Call** reminders for high-risk specialties (**Psychiatry**, **Dermatology**), advance bookings (>7 days), and patients with prior no-shows.
2. **Seasonal Resource Planning:** Allocate additional doctor slots and support staff during **Q4 peak months** (October–December) to handle seasonal surges without increasing wait times.
3. **Waitlist Backfilling for High-Fee Slots:** Implement automated waitlist notifications to quickly fill last-minute cancellations or unconfirmed slots in high-revenue categories.
4. **Promote Digital & Home Visit Channels:** Leverage the high adoption of the **Apollo App** to offer seamless one-tap rescheduling and targeted promotions for high-margin **Home Visit** consultations.

---

## Repository Structure
```text
Apollo_Python_EDA_Project/
│
├── Apollo_Hospitals_EDA.ipynb      # Complete Jupyter Notebook with code, charts & insights
├── apollo_appointments_fact.csv    # Appointment fact dataset (75,000 records)
├── apollo_doctors_dim.csv          # Doctor dimension dataset (320 records)
└── README.md                       # Project documentation and summary of findings
```

## How to Run Locally
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/Apollo_Python_EDA_Project.git
   ```
2. Navigate to the project folder and install dependencies:
   ```bash
   pip install pandas numpy matplotlib seaborn jupyter
   ```
3. Launch Jupyter Notebook and open `Apollo_Hospitals_EDA.ipynb`:
   ```bash
   jupyter notebook
   ```