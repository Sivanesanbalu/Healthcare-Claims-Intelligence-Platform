"use client";

import Sidebar from "@/components/layout/Sidebar";
import Header from "@/components/layout/Header";

import ClaimStatusChart from "@/components/trends/ClaimStatusChart";
import FraudTypeChart from "@/components/trends/FraudTypeChart";
import MonthlyClaimsChart from "@/components/trends/MonthlyClaimsChart";
import DiagnosisChart from "@/components/trends/DiagnosisChart";
import StateChart from "@/components/trends/StateChart";

export default function TrendsPage() {
  return (
    <main className="flex h-screen">
      {/* Sidebar */}
      <Sidebar />

      {/* Main Content */}
      <div className="flex-1 bg-slate-100 overflow-auto">
        <Header />

        <div className="p-8">
          <h1 className="text-5xl font-bold mb-8">
            Trends Analytics
          </h1>

          {/* Row 1 */}
          <div className="grid grid-cols-2 gap-6">
            <ClaimStatusChart />
            <FraudTypeChart />
          </div>

          {/* Row 2 */}
          <div className="mt-6">
            <MonthlyClaimsChart />
          </div>

          {/* Row 3 */}
          <div className="grid grid-cols-2 gap-6 mt-6">
            <DiagnosisChart />
            <StateChart />
          </div>
        </div>
      </div>
    </main>
  );
}