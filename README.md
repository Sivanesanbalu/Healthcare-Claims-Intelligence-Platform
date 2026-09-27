# 🏥 Healthcare Claims Intelligence & Fraud Detection Platform

[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://reactjs.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![TailwindCSS](https://img.shields.io/badge/TailwindCSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)](https://tailwindcss.com/)

An end-to-end intelligent platform designed for automated healthcare insurance claims processing, comprehensive feature engineering, machine learning-driven fraud classification, and interactive operational intelligence.

---

## 🌟 Key Features

- **Automated Claims Analytics & Validation:** Parses structured claims data, validates policy coverage, and computes risk scores across submitted claims.
- **Machine Learning Fraud Detection:** Uses supervised anomaly and fraud classification models trained on clinical and billing patterns to detect fraudulent submissions and overbilling.
- **Provider & Hospital Analytics:** Identifies high-risk billing outliers, flag unusual treatment patterns, and monitors provider billing volume trends.
- **Investigation Workflow:** Dedicated triage dashboard for insurance claim adjusters and auditors to flag, review, approve, or reject suspicious claims.
- **Dynamic Interactive Dashboard:** Modern React frontend featuring real-time charts, trend analysis, hospital insights, and Excel report export utilities.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Claims Data / CSV Upload] --> B[Validation & Schema Check]
    B --> C[Feature Engineering & Transformation Pipeline]
    C --> D[ML Fraud Detection & Risk Scoring Models]
    D --> E[FastAPI REST API Layer]
    E --> F[Investigation & Claims Adjustment Endpoints]
    E --> G[Provider & Hospital Analytics Endpoints]
    E --> H[React Vite Analytics Dashboard]
```

---

## 📁 Repository Structure

```text
Healthcare-Claims-Intelligence-Platform/
├── backend/
│   ├── models/                # Trained ML models and feature encoders
│   ├── reports/               # Output analytical reports and logs
│   ├── results/               # Fraud classification benchmarks
│   ├── requirements.txt       # Python dependencies
│   └── src/
│       ├── api/               # FastAPI modular route handlers
│       │   ├── claim.py
│       │   ├── dashboard.py
│       │   ├── fraud.py
│       │   ├── hospitals.py
│       │   ├── investigation.py
│       │   ├── patients.py
│       │   └── providers.py
│       ├── eda/               # Exploratory Data Analysis notebooks & scripts
│       ├── feature_engineering/ # Preprocessing, scaling & categorical encoders
│       ├── fraud/             # ML inference pipelines & scoring algorithms
│       ├── integration/       # Data ingestion pipelines
│       ├── sql/               # Analytical queries & schemas
│       ├── validation/        # Claim consistency & compliance validators
│       └── main.py            # FastAPI Application Entrypoint
└── healthcare-claims-frontend/
    ├── src/                   # React components, views & analytics charts
    ├── package.json           # Frontend dependencies
    └── vite.config.ts         # Vite build configuration
```

---

## 🚀 Quickstart Guide

### 1. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn src.main:app --reload --port 8000
```

API docs will be available at: `http://localhost:8000/docs`

### 2. Frontend Setup

```bash
cd healthcare-claims-frontend
npm install
npm run dev
```

Dashboard will launch at: `http://localhost:5173`

---

## 📊 Tech Stack

- **Backend:** Python 3.10+, FastAPI, Uvicorn, Pydantic, Pandas, NumPy, Scikit-learn
- **Frontend:** React, Vite, TailwindCSS, Lucide Icons, Recharts
- **Storage & Reports:** OpenPyXL, SQLite / PostgreSQL, Joblib

---

## 👤 Author

**Sivanesan B**  
- Portfolio: [sivanesanbalu.netlify.app](https://sivanesanbalu.netlify.app)  
- LinkedIn: [linkedin.com/in/sivanesan-b-871ba7264](https://www.linkedin.com/in/sivanesan-b-871ba7264/)  
- Email: apsiva69@gmail.com
