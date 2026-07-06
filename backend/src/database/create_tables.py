from sqlalchemy import text
from db_config import engine

with engine.begin() as conn:

    # ==================================================
    # Patients Table
    # ==================================================

    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS patients (

        patient_id VARCHAR(20) PRIMARY KEY,
        patient_name VARCHAR(100),
        age INT,
        gender VARCHAR(20),
        state VARCHAR(100),
        phone VARCHAR(30),
        email VARCHAR(100)

    );
    """))

    # ==================================================
    # Providers Table
    # ==================================================

    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS providers (

        provider_id VARCHAR(20) PRIMARY KEY,
        provider_name VARCHAR(100),
        specialization VARCHAR(100),
        experience_years INT,
        city VARCHAR(100),
        state VARCHAR(100),
        license_number VARCHAR(100)

    );
    """))

    # ==================================================
    # Hospitals Table
    # ==================================================

    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS hospitals (

        hospital_id VARCHAR(20) PRIMARY KEY,
        hospital_name VARCHAR(150),
        hospital_type VARCHAR(100),
        city VARCHAR(100),
        state VARCHAR(100),
        beds INT

    );
    """))

    # ==================================================
    # Insurance Table
    # ==================================================

    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS insurance (

        insurance_id VARCHAR(20) PRIMARY KEY,
        insurance_company VARCHAR(150)

    );
    """))

    # ==================================================
    # Diagnosis Table
    # ==================================================

    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS diagnosis (

        diagnosis_code VARCHAR(20) PRIMARY KEY,
        diagnosis VARCHAR(255)

    );
    """))

    # ==================================================
    # Procedures Table
    # ==================================================

    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS procedures (

        procedure_code VARCHAR(20) PRIMARY KEY,
        procedure_name VARCHAR(255)

    );
    """))

    # ==================================================
    # Claims Table
    # ==================================================

    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS claims (

        claim_id VARCHAR(30) PRIMARY KEY,

        patient_id VARCHAR(20) NOT NULL,

        provider_id VARCHAR(20) NOT NULL,

        hospital_id VARCHAR(20) NOT NULL,

        insurance_id VARCHAR(20) NOT NULL,

        diagnosis_code VARCHAR(20) NOT NULL,

        procedure_code VARCHAR(20) NOT NULL,

        claim_amount NUMERIC(12,2) NOT NULL,

        paid_amount NUMERIC(12,2) NOT NULL,

        claim_date DATE NOT NULL,

        status VARCHAR(30),

        claim_type VARCHAR(30),

        fraud_flag BOOLEAN DEFAULT FALSE,

        fraud_type VARCHAR(100),

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        CONSTRAINT fk_patient
            FOREIGN KEY (patient_id)
            REFERENCES patients(patient_id),

        CONSTRAINT fk_provider
            FOREIGN KEY (provider_id)
            REFERENCES providers(provider_id),

        CONSTRAINT fk_hospital
            FOREIGN KEY (hospital_id)
            REFERENCES hospitals(hospital_id),

        CONSTRAINT fk_insurance
            FOREIGN KEY (insurance_id)
            REFERENCES insurance(insurance_id),

        CONSTRAINT fk_diagnosis
            FOREIGN KEY (diagnosis_code)
            REFERENCES diagnosis(diagnosis_code),

        CONSTRAINT fk_procedure
            FOREIGN KEY (procedure_code)
            REFERENCES procedures(procedure_code)

    );
    """))

    # ==================================================
    # Indexes
    # ==================================================

    conn.execute(text("""
    CREATE INDEX IF NOT EXISTS idx_claim_patient
    ON claims(patient_id);
    """))

    conn.execute(text("""
    CREATE INDEX IF NOT EXISTS idx_claim_provider
    ON claims(provider_id);
    """))

    conn.execute(text("""
    CREATE INDEX IF NOT EXISTS idx_claim_hospital
    ON claims(hospital_id);
    """))

    conn.execute(text("""
    CREATE INDEX IF NOT EXISTS idx_claim_insurance
    ON claims(insurance_id);
    """))

    conn.execute(text("""
    CREATE INDEX IF NOT EXISTS idx_claim_date
    ON claims(claim_date);
    """))

    conn.execute(text("""
    CREATE INDEX IF NOT EXISTS idx_claim_status
    ON claims(status);
    """))

    conn.execute(text("""
    CREATE INDEX IF NOT EXISTS idx_claim_fraud
    ON claims(fraud_flag);
    """))

print("=" * 60)
print("Healthcare Claims Enterprise Database")
print("=" * 60)
print("✓ Patients Table")
print("✓ Providers Table")
print("✓ Hospitals Table")
print("✓ Insurance Table")
print("✓ Diagnosis Table")
print("✓ Procedures Table")
print("✓ Claims Table")
print("✓ Performance Indexes Created")
print("=" * 60)
print("Database Initialized Successfully!")