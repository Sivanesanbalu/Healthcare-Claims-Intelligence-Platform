"use client";

import { useEffect, useState } from "react";
import { getProviders } from "@/lib/api";

export default function ProvidersTable() {

    const [providers, setProviders] = useState([]);

    useEffect(() => {
        getProviders().then(setProviders);
    }, []);

    return (

        <div className="bg-white rounded-2xl shadow">

            <table className="w-full">

                <thead className="border-b">

                    <tr>

                        <th className="text-left p-4">Provider</th>

                        <th>Specialization</th>

                        <th>Total Claims</th>

                        <th>Total Amount</th>

                        <th>Fraud %</th>

                        <th>Risk</th>

                    </tr>

                </thead>

                <tbody>

                    {providers.map((p: any) => (

                        <tr
                            key={p.provider_id}
                            className="border-b hover:bg-slate-50"
                        >

                            <td className="p-4">

                                <div className="font-semibold">
                                    {p.provider_name}
                                </div>

                                <div className="text-sm text-gray-500">
                                    {p.provider_id}
                                </div>

                            </td>

                            <td>{p.specialization}</td>

                            <td>{p.total_claims}</td>

                            <td>
                                ₹{p.total_claim_amount.toLocaleString()}
                            </td>

                            <td>
                                {p.fraud_percentage}%
                            </td>

                            <td>

                                <span
                                    className={`px-3 py-1 rounded-full text-white

                                    ${
                                        p.risk_category === "High"
                                            ? "bg-red-500"
                                            : p.risk_category === "Medium"
                                            ? "bg-yellow-500"
                                            : "bg-green-500"
                                    }
                                `}
                                >
                                    {p.risk_category}
                                </span>

                            </td>

                        </tr>

                    ))}

                </tbody>

            </table>

        </div>

    );
}