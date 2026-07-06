"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

import Sidebar from "@/components/layout/Sidebar";
import Header from "@/components/layout/Header";
import { getPatients } from "@/lib/api";

export default function PatientsPage() {
  const [patients, setPatients] = useState<any[]>([]);

  useEffect(() => {
    getPatients().then((data) => setPatients(data));
  }, []);

  return (
    <main className="flex h-screen">
      <Sidebar />

      <div className="flex-1 bg-slate-100 overflow-auto">
        <Header />

        <div className="p-8">
          <h1 className="text-4xl font-bold mb-8">
            Patients Analytics
          </h1>

          <div className="rounded-2xl bg-white shadow overflow-auto">
            <table className="w-full">
              <thead className="bg-gray-50 border-b">
                <tr>
                  <th className="p-4 text-left">Patient</th>
                  <th className="p-4 text-left">Age</th>
                  <th className="p-4 text-left">Gender</th>
                  <th className="p-4 text-left">State</th>
                  <th className="p-4 text-left">Claims</th>
                  <th className="p-4 text-left">Providers</th>
                  <th className="p-4 text-left">Hospitals</th>
                  <th className="p-4 text-left">Amount</th>
                  <th className="p-4 text-left">Fraud %</th>
                  <th className="p-4 text-left">Risk</th>
                  <th className="p-4 text-center">Action</th>
                </tr>
              </thead>

              <tbody>
                {patients.map((p: any) => (
                  <tr
                    key={p.patient_id}
                    className="border-b hover:bg-gray-50"
                  >
                    <td className="p-4">
                      <div className="font-semibold">
                        {p.patient_name}
                      </div>

                      <div className="text-gray-500 text-sm">
                        {p.patient_id}
                      </div>
                    </td>

                    <td className="p-4">{p.age}</td>

                    <td className="p-4">{p.gender}</td>

                    <td className="p-4">{p.state}</td>

                    <td className="p-4">{p.total_claims}</td>

                    <td className="p-4">{p.providers_visited}</td>

                    <td className="p-4">{p.hospitals_visited}</td>

                    <td className="p-4">
                      ₹{Number(p.total_claim_amount).toLocaleString()}
                    </td>

                    <td className="p-4">
                      {p.fraud_percentage}%
                    </td>

                    <td className="p-4">
                      <span
                        className={`px-3 py-1 rounded-full text-white ${
                          p.risk_category === "High"
                            ? "bg-red-500"
                            : p.risk_category === "Medium"
                            ? "bg-yellow-500"
                            : "bg-green-500"
                        }`}
                      >
                        {p.risk_category}
                      </span>
                    </td>

                    <td className="p-4 text-center">
                      <Link
                        href={`/patients/${p.patient_id}`}
                        className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg transition"
                      >
                        View Analytics
                      </Link>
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