"use client";

import { useEffect, useState } from "react";

import Sidebar from "@/components/layout/Sidebar";
import Header from "@/components/layout/Header";
import KPICard from "@/components/dashboard/KPICard";

import RevenueChart from "@/components/charts/RevenueChart";
import FraudChart from "@/components/charts/FraudChart";
import ClaimStatusChart from "@/components/charts/ClaimStatusChart";
import api from "@/lib/api";

import {
  FileText,
  CheckCircle,
  Clock3,
  XCircle,
  ShieldAlert,
  AlertTriangle,
  Loader2,
} from "lucide-react";

export default function DashboardPage() {
  const [summary, setSummary] = useState<any>(null);

  useEffect(() => {
    api
      .get("/dashboard-summary")
      .then((res) => {
        setSummary(res.data);
      })
      .catch(console.error);
  }, []);

  if (!summary) {
    return (
      <div className="flex h-screen w-screen flex-col items-center justify-center bg-slate-50 gap-3">
        <Loader2 className="h-10 w-10 animate-spin text-blue-600" />
        <p className="text-sm font-medium text-slate-500 animate-pulse">
          Loading dashboard metrics...
        </p>
      </div>
    );
  }

  return (
    <main className="flex h-screen w-full overflow-hidden bg-slate-50 text-slate-900">
      <Sidebar />

      <div className="flex-1 flex flex-col min-w-0 overflow-auto">
        <Header />

        <div className="p-6 max-w-[1600px] w-full mx-auto space-y-6">
          {/* Header Section */}
          <div>
            <h1 className="text-3xl font-bold tracking-tight text-slate-900">
              Dashboard
            </h1>
            <p className="text-sm text-slate-500 mt-1">
              Overview of claims processing, risk assessments, and financial performance.
            </p>
          </div>

          {/* Fixed Grid: Reverted to 3 columns max so cards don't squish icons */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            <KPICard
              title="Total Claims"
              value={summary.total_claims}
              subtitle="All Claims"
              color="bg-blue-100"
              icon={<FileText size={24} className="text-blue-600" />}
            />

            <KPICard
              title="Approved"
              value={summary.approved}
              subtitle="Approved Claims"
              color="bg-emerald-100"
              icon={<CheckCircle size={24} className="text-emerald-600" />}
            />

            <KPICard
              title="Pending"
              value={summary.pending}
              subtitle="Pending Review"
              color="bg-amber-100"
              icon={<Clock3 size={24} className="text-amber-600" />}
            />

            <KPICard
              title="Rejected"
              value={summary.rejected}
              subtitle="Rejected Claims"
              color="bg-rose-100"
              icon={<XCircle size={24} className="text-rose-600" />}
            />

            <KPICard
              title="Fraud Claims"
              value={summary.fraud_claims}
              subtitle="Detected Fraud"
              color="bg-red-100"
              icon={<ShieldAlert size={24} className="text-red-600" />}
            />

            <KPICard
              title="High Risk"
              value={summary.high_risk}
              subtitle="AI Prediction"
              color="bg-orange-100"
              icon={<AlertTriangle size={24} className="text-orange-600" />}
            />
          </div>

          {/* Charts Grid */}
          <div className="grid grid-cols-1 xl:grid-cols-2 gap-6">
            <div className="bg-white p-5 rounded-xl border border-slate-200/80 shadow-sm">
              <RevenueChart />
            </div>

            <div className="bg-white p-5 rounded-xl border border-slate-200/80 shadow-sm">
              <FraudChart />
            </div>

            <div className="xl:col-span-2 bg-white p-5 rounded-xl border border-slate-200/80 shadow-sm">
              <ClaimStatusChart />
            </div>
          </div>
        </div>
      </div>
    </main>
  );
}