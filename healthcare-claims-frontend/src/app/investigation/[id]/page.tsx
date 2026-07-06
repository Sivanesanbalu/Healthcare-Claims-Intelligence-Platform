"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import {
  ShieldAlert,
  AlertTriangle,
  CheckCircle,
  Hospital,
  User,
  IndianRupee,
} from "lucide-react";

import { getInvestigation } from "@/lib/api";

export default function InvestigationPage() {

  const { id } = useParams();

  const [data, setData] = useState<any>(null);

  useEffect(() => {
    if (id) {
      loadInvestigation();
    }
  }, [id]);

  const loadInvestigation = async () => {
    const res = await getInvestigation(id as string);
    setData(res);
  };

  if (!data) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-100">
        <h1 className="text-3xl font-bold">
          Loading Investigation...
        </h1>
      </div>
    );
  }

  return (
    <main className="min-h-screen bg-slate-100 p-10">

      <h1 className="text-5xl font-bold mb-10">
        Fraud Investigation
      </h1>

      <div className="grid grid-cols-3 gap-8">

        {/* Left */}

        <div className="col-span-2 space-y-8">

          {/* Risk */}

          <div className="bg-white rounded-2xl shadow-lg p-8">

            <div className="flex items-center gap-4">

              <ShieldAlert
                size={45}
                className="text-red-600"
              />

              <div>

                <h2 className="text-3xl font-bold">
                  Risk Score
                </h2>

                <p className="text-6xl font-bold mt-3">

                  {data.risk_score}

                </p>

              </div>

            </div>

            <div className="mt-8">

              <span
                className={`px-5 py-2 rounded-full text-white font-bold text-lg ${
                  data.risk_level === "High"
                    ? "bg-red-600"
                    : data.risk_level === "Medium"
                    ? "bg-yellow-500"
                    : "bg-green-600"
                }`}
              >
                {data.risk_level.toUpperCase()} RISK
              </span>

            </div>

          </div>

          {/* Reasons */}

          <div className="bg-white rounded-2xl shadow-lg p-8">

            <h2 className="text-3xl font-bold mb-6">
              Investigation Reasons
            </h2>

            {data.reasons.length === 0 ? (

              <div className="flex items-center gap-3 text-green-600 text-xl">

                <CheckCircle />

                <span>No suspicious activity detected.</span>

              </div>

            ) : (

              <div className="space-y-4">

                {data.reasons.map(
                  (reason: string, index: number) => (

                    <div
                      key={index}
                      className="flex items-center gap-3 text-lg"
                    >

                      <AlertTriangle className="text-red-600" />

                      <span>{reason}</span>

                    </div>

                  )
                )}

              </div>

            )}

          </div>

          {/* Recommendation */}

          <div className="bg-white rounded-2xl shadow-lg p-8">

            <h2 className="text-3xl font-bold mb-5">
              Recommendation
            </h2>

            <p className="text-xl font-semibold text-blue-700">
              {data.recommendation}
            </p>

          </div>

        </div>

        {/* Right */}

        <div className="space-y-8">

          <div className="bg-white rounded-2xl shadow-lg p-8">

            <h2 className="text-2xl font-bold mb-6">
              Claim Summary
            </h2>

            <div className="space-y-5">

              <div className="flex items-center gap-3">

                <User className="text-blue-600" />

                <span>{data.patient_name}</span>

              </div>

              <div className="flex items-center gap-3">

                <Hospital className="text-green-600" />

                <span>{data.hospital_name}</span>

              </div>

              <div className="flex items-center gap-3">

                <ShieldAlert className="text-purple-600" />

                <span>{data.provider_name}</span>

              </div>

              <div className="flex items-center gap-3">

                <IndianRupee className="text-red-600" />

                <span>
                  Claim Amount :
                  ₹{Number(data.claim_amount).toLocaleString()}
                </span>

              </div>

              <div className="flex items-center gap-3">

                <IndianRupee className="text-green-600" />

                <span>
                  Paid Amount :
                  ₹{Number(data.paid_amount).toLocaleString()}
                </span>

              </div>

              <div>

                <span className="font-bold">
                  Fraud Flag :
                </span>{" "}

                {data.fraud_flag ? (

                  <span className="text-red-600 font-bold">

                    YES

                  </span>

                ) : (

                  <span className="text-green-600 font-bold">

                    NO

                  </span>

                )}

              </div>

              <div>

                <span className="font-bold">
                  Fraud Type :
                </span>{" "}

                {data.fraud_type}

              </div>

            </div>

          </div>

        </div>

      </div>

    </main>
  );
}