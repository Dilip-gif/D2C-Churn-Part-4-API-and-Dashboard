# Part 5: Customer Intelligence & Retention Engine (SaaS Dashboard)

## Overview
This folder contains the frontend application for the D2C Customer Churn Capstone. Built with **Streamlit**, this interactive dashboard serves as the "face" of the machine learning pipeline. It allows marketing and retention teams to query individual customers, view their mathematical churn probability, and receive dynamic, AI-generated retention strategies.

This frontend is strictly **decoupled** from the machine learning logic. It acts as an API client, sending sanitized JSON payloads to the FastAPI backend (Part 4) and rendering the predictions in a premium, 360-degree user interface.

## 🌟 Key Features
* **Explainable AI (XAI) Summaries:** Translates complex XGBoost probabilities and RFM metrics into readable, deterministic text summaries, explaining *why* a customer is churning without hallucinating data.
* **Decoupled API Architecture:** Communicates with the FastAPI backend via the `requests` library, featuring robust JSON sanitization (handling `NaN` values) to ensure zero 422 API errors.
* **Interactive Customer Profile (Radar Chart):** Utilizes `Plotly Graph Objects` to render a read-only, locked multi-axis radar chart visualizing a customer's Engagement, Loyalty, Spend Velocity, and Friction.
* **360-Degree Historical View:** Integrates directly with raw transactional tables (`orders.csv`, `web_sessions`, `support_tickets`) using an interactive tabbed layout.

## 📂 Folder Structure
Ensure your `Part_5_Dashboard` directory is structured as follows before running:

```text
Part_5_Dashboard/
│
├── data/                             # All data is excluded via .gitignore
│   ├── orders.csv
│   ├── web_events_snapshot.csv
│   ├── support_tickets.csv
│   ├── intervention_history.csv
│   └── real_customer_database.csv    # Generated in Part 3!
│
├── dashboard.py                      # The main Streamlit application
├── README.md 
└── requirements.txt                  # Frontend dependencies
```
## 💾 Data Setup
To run this repository locally, you will need to map the original dataset:
1. Download the dataset from this [Google Drive Link](https://drive.google.com/drive/folders/1PmLapJI1VSDgvl_AxARNKwM1MCd3WFX0?usp=sharing).
2. Place the downloaded `.csv` files inside a folder named `data/` in the root directory of this project.

# ⚙️ Quick Setup Guide

Follow these steps to set up your local environment and install the required dependencies.

### 1. Create a Virtual Environment
Navigate to the project folder in your terminal and run:
```bash
python -m venv .venv
```
## 2. Activate the Environment
### Windows (Command Prompt / PowerShell):

DOS
```
.venv\Scripts\activate
```
### macOS / Linux:

Bash
```
source .venv/bin/activate
```
(You will know it worked if (.venv) appears at the start of your terminal line).

## 3. Install Dependencies
With the environment active, install the required packages:

Bash
```
pip install -r requirements.txt
```
## 4. Deactivate (When Finished)
To leave the virtual environment, simply run:

Bash
```
deactivate
```

## 🚀 Data Pipeline & How to Run
Because this project utilizes a decoupled architecture and respects enterprise data privacy, you must generate the data artifacts and run two separate servers.

## Step 1: Stage the Data
For privacy, the data/ folder is not tracked by Git. Before running the dashboard:

Download the raw project datasets (orders.csv, etc.) from the provided links [Google Drive Link](https://drive.google.com/drive/folders/1PmLapJI1VSDgvl_AxARNKwM1MCd3WFX0?usp=sharing).

Run the Jupyter Notebook in Part 3 to generate the final real_customer_database.csv (the engineered features).

Place all raw CSVs and the newly generated real_customer_database.csv into the Part_5_Dashboard/data/ folder.

## Step 2: Start the "Brain" (Backend)
Open your first terminal, navigate to your Part_4_FastAPI folder, activate its environment, and start the local API server:

Bash
```
uvicorn app.main:app --reload
```
(Ensure it successfully boots up on http://127.0.0.1:8000)

## Step 3: Start the "Face" (Frontend)
Open a second terminal, navigate to this Part_5_Dashboard folder, ensure your .venv is activated, and launch the Streamlit app:

Bash
```
streamlit run dashboard.py
```
## 🧪 Testing the Dashboard
Enter a valid Customer ID from your dataset into the search bar (e.g., CUST00004).

The UI is locked to the official project snapshot boundary (Sept 30, 2025) to prevent data leakage.

Click "Generate Customer Profile" to ping the API and render the comprehensive XAI report and historical data tabs.