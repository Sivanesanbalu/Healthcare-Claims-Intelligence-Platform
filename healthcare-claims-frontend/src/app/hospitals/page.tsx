"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

import Sidebar from "@/components/layout/Sidebar";
import Header from "@/components/layout/Header";
import { getHospitals } from "@/lib/api";

export default function HospitalsPage() {
  const [hospitals, setHospitals] = useState<any[]>([]);

  useEffect(() => {
    getHospitals().then((data) => {
      setHospitals(data);
    });
  }, []);

  return (
    <main className="flex h-screen">
      <Sidebar />

      <div className="flex-1 bg-slate-100 overflow-auto">
        <Header />

        <div className="p-8">

          <h1 className="text-4xl font-bold mb-8">
            Hospitals Analytics
          </h1>

          <div className="rounded-2xl bg-white shadow overflow-auto">

            <table className="w-full">

              <thead className="border-b bg-gray-50">
                <tr>
                  <th className="p-4 text-left">Hospital</th>
                  <th className="p-4 text-left">Type</th>
                  <th className="p-4 text-left">City</th>
                  <th className="p-4 text-left">Claims</th>
                  <th className="p-4 text-left">Amount</th>
                  <th className="p-4 text-left">Fraud %</th>
                  <th className="p-4 text-left">Risk</th>
                  <th className="p-4 text-center">Action</th>
                </tr>
              </thead>

              <tbody>

                {hospitals.map((h) => (

                  <tr
                    key={h.hospital_id}
                    className="border-b hover:bg-gray-50 transition"
                  >

                    <td className="p-4">
                      <div className="font-semibold">
                        {h.hospital_name}
                      </div>

                      <div className="text-gray-500 text-sm">
                        {h.hospital_id}
                      </div>
                    </td>

                    <td className="p-4">
                      {h.hospital_type}
                    </td>

                    <td className="p-4">
                      {h.city}, {h.state}
                    </td>

                    <td className="p-4">
                      {h.total_claims}
                    </td>

                    <td className="p-4">
                      ₹{Number(h.total_claim_amount).toLocaleString()}
                    </td>

                    <td className="p-4">
                      {h.fraud_percentage}%
                    </td>

                    <td className="p-4">
                      <span
                        className={`px-3 py-1 rounded-full text-white font-semibold
                        ${
                          h.risk_category === "High"
                            ? "bg-red-500"
                            : h.risk_category === "Medium"
                            ? "bg-yellow-500"
                            : "bg-green-500"
                        }`}
                      >
                        {h.risk_category}
                      </span>
                    </td>

                    <td className="p-4 text-center">
                      <Link
                        href={`/hospitals/${h.hospital_id}`}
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