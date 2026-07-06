import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export default api;

export const getDashboard = () => api.get("/dashboard");

export const getRevenueTrend = () =>
  api.get("/revenue-trend");


export const getProviders = async () => {
  const res = await api.get("/providers");
  return res.data;
};

export const getHospitals = async () => {
  const res = await api.get("/hospitals");
  return res.data;
};
export const getPatients = async () => {
  const res = await api.get("/patients");
  return res.data;
};
export const getFraud = async () => {
  const res = await api.get("/fraud");
  return res.data;
};

export const getDiagnosis = async () => {
  const res = await api.get("/diagnosis");
  return res.data;
};

export const getStateClaims = async () => {
  const res = await api.get("/state-claims");
  return res.data;
};

export const getMonthlyClaims = async () => {
  const res = await api.get("/monthly-claims");
  return res.data;
};

export const getFraudTypes = async () => {
  const res = await api.get("/fraud-types");
  return res.data;
};


export const predictFraud = async (data: {
  claim_amount: number;
  paid_amount: number;
  age: number;
  length_of_stay: number;
}) => {
  const res = await api.post("/predict", data);
  return res.data;
};

export const searchClaims = async (q: string) => {
  const res = await api.get(`/search?q=${q}`);
  return res.data;
};

export const getClaim = async (id: string) => {
  const res = await api.get(`/claim/${id}`);
  return res.data;
};
export const downloadClaimPDF = (id: string) => {
  window.open(
    `http://127.0.0.1:8000/claim/${id}/pdf`,
    "_blank"
  );
};


export const downloadClaimExcel = (claimId: string) => {
  window.open(
    `http://127.0.0.1:8000/claim/${claimId}/excel`,
    "_blank"
  );
};

export async function getDashboardSummary() {
  const res = await fetch("http://127.0.0.1:8000/dashboard-summary");

  if (!res.ok) {
    throw new Error("Failed to fetch dashboard summary");
  }

  return res.json();
}

export const getMonthlyRevenue = async () => {
  const res = await api.get("/charts/monthly-revenue");
  return res.data;
};

export const getFraudTrend = async () => {
  const res = await api.get("/charts/fraud-trend");
  return res.data;
};

export const getClaimStatus = async () => {
  const res = await api.get("/charts/claim-status");
  return res.data;
};
export const getInvestigation = async (claimId: string) => {
  const res = await api.get(`/investigation/${claimId}`);
  return res.data;
};



export const getProvider = async (providerId: string) => {
  const res = await api.get(`/provider/${providerId}`);
  return res.data;
};

export const getHospital = async (hospitalId: string) => {
  const res = await api.get(`/hospital/${hospitalId}`);
  return res.data;
};
export const getPatient = async (patientId: string) => {
  const res = await api.get(`/patient/${patientId}`);
  return res.data;
};