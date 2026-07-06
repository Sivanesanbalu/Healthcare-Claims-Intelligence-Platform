"use client";

import { useEffect, useState } from "react";
import Sidebar from "@/components/layout/Sidebar";
import Header from "@/components/layout/Header";
import { getFraud } from "@/lib/api";

export default function FraudPage() {
  const [fraud, setFraud] = useState([]);

  useEffect(() => {
    getFraud().then(setFraud);
  }, []);

  return (
    <main className="flex h-screen">
      <Sidebar />

      <div className="flex-1 bg-slate-100 overflow-auto">
        <Header />

        <div className="p-8">

          <h1 className="text-4xl font-bold mb-8">
            Fraud Analytics
          </h1>

          <div className="rounded-2xl bg-white shadow overflow-hidden">

            <table className="w-full">

              <thead className="border-b bg-gray-50">

                <tr className="text-left">

                  <th className="p-4">Claim ID</th>
                  <th>Patient</th>
                  <th>Provider</th>
                  <th>Hospital</th>
                  <th>Diagnosis</th>
                  <th>Claim Amount</th>
                  <th>Status</th>
                  <th>Fraud Type</th>
                  <th>Risk</th>

                </tr>

              </thead>

              <tbody>

                {fraud.map((item: any) => (

                  <tr
                    key={item.claim_id}
                    className="border-b hover:bg-gray-50"
                  >

                    <td className="p-4">
                      {item.claim_id}
                    </td>

                    <td>{item.patient_name}</td>

                    <td>{item.provider_name}</td>

                    <td>{item.hospital_name}</td>

                    <td>{item.diagnosis}</td>

                    <td>
                      ₹{item.claim_amount.toLocaleString()}
                    </td>

                    <td>{item.status}</td>

                    <td>{item.fraud_type}</td>

                    <td>

                      <span
                        className={`px-3 py-1 rounded-full text-white text-sm

                        ${
                          item.risk_category === "High"
                            ? "bg-red-500"
                            : item.risk_category === "Medium"
                            ? "bg-yellow-500"
                            : "bg-green-500"
                        }

                        `}
                      >
                        {item.risk_category}
                      </span>

                    </td>

                  </tr>

                ))}

              </tbody>

            </table>

          </div>

        </div>

      </div>

    </main>
  );
}