from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.dashboard import router as dashboard_router
from src.api.providers import router as providers_router
from src.api.hospitals import router as hospital_router
from src.api.patients import router as patients_router
from src.api.fraud import router as fraud_router
from src.api.trends import router as trends_router
from src.api.predict import router as predict_router
from src.api.search import router as search_router
from src.api.claim import router as claim_router
from src.api.export import router as export_router
from src.api.export_excel import router as excel_router
from src.api.dashboard_summary import router as dashboard_summary_router
from src.api.charts import router as charts_router
from src.api.fraud_chart import router as fraud_chart_router
from src.api.claim_status_chart import router as claim_status_chart_router
from src.api.investigation import router as investigation_router
from src.api.provider_analytics import router as provider_router
from src.api.hospital_details import router as hospital_details_router
from src.api.patients import router as patients_router
app = FastAPI(
    title="Healthcare Claims Intelligence Platform",
    version="1.0.0",
    description="Healthcare Claims Analytics & Fraud Detection API"
)
app.include_router(dashboard_router)
app.include_router(providers_router)
app.include_router(hospital_router)
app.include_router(patients_router)
app.include_router(fraud_router)
app.include_router(trends_router)
app.include_router(predict_router)
app.include_router(search_router)
app.include_router(claim_router)
app.include_router(export_router)
app.include_router(excel_router)
app.include_router(dashboard_summary_router)
app.include_router(charts_router)
app.include_router(fraud_chart_router)
app.include_router(claim_status_chart_router)
app.include_router(investigation_router)
app.include_router(provider_router)
app.include_router(hospital_details_router)

# CORS (Allow Next.js Frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root API
@app.get("/")
def home():
    return {
        "message": "Healthcare Claims Intelligence Platform API",
        "status": "Running",
        "version": "1.0.0"
    }

# Health Check
@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }

# Register Routers
app.include_router(dashboard_router)
app.include_router(trends_router)

print("=" * 60)
print("Healthcare Claims Intelligence Platform")
print("=" * 60)
print("FastAPI Server Started Successfully")