"use client";

import Sidebar from "@/components/layout/Sidebar";
import Header from "@/components/layout/Header";
import PredictionForm from "@/components/prediction/PredictionForm";
export default function PredictionPage() {
  return (
    <main className="flex h-screen">

      <Sidebar />

      <div className="flex-1 bg-slate-100 overflow-auto">

        <Header />

        <div className="p-8">

          <h1 className="text-5xl font-bold mb-8">
            AI Fraud Prediction
          </h1>

          <PredictionForm />

        </div>

      </div>

    </main>
  );
}