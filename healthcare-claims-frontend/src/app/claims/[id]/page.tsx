"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { Download, Search } from "lucide-react";
import Link from "next/link";

import {
  getClaim,
  downloadClaimPDF,
  downloadClaimExcel,
} from "@/lib/api";

export default function ClaimPage() {
  const { id } = useParams();

  const [claim, setClaim] = useState<any>(null);

  useEffect(() => {
    if (id) {
      loadClaim();
    }
  }, [id]);

  const loadClaim = async () => {
    const data = await getClaim(id as string);
    setClaim(data);
  };

  if (!claim) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-100">
        <h1 className="text-3xl font-bold">
          Loading Claim...
        </h1>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-100 p-10">

      {/* Header */}

      <div className="flex justify-between items-center mb-10">

        <h1 className="text-5xl font-bold">
          Claim Details
        </h1>

        <div className="flex gap-4">

          {/* PDF */}

          <button
            onClick={() => downloadClaimPDF(claim.claim_id)}
            className="bg-red-600 hover:bg-red-700 text-white px-6 py-3 rounded-xl font-bold flex items-center gap-2 transition"
          >
            <Download size={18} />
            Download PDF
          </button>

          {/* Excel */}

          <button
            onClick={() => downloadClaimExcel(claim.claim_id)}
            className="bg-green-600 hover:bg-green-700 text-white px-6 py-3 rounded-xl font-bold flex items-center gap-2 transition"
          >
            <Download size={18} />
            Download Excel
          </button>

          {/* Investigation */}

          <Link
            href={`/investigation/${claim.claim_id}`}
            className="bg-orange-600 hover:bg-orange-700 text-white px-6 py-3 rounded-xl font-bold flex items-center gap-2 transition"
          >
            <Search size={18} />
            Investigate Claim
          </Link>

        </div>

      </div>

      <div className="grid grid-cols-2 gap-8">

        {/* Claim Information */}

        <div className="bg-white rounded-2xl shadow-lg p-8">

          <h2 className="text-3xl font-bold mb-6">
            Claim Information
          </h2>

          <div className="space-y-3 text-lg">

            <p><b>Claim ID:</b> {claim.claim_id}</p>

            <p><b>Status:</b> {claim.status}</p>

            <p><b>Claim Type:</b> {claim.claim_type}</p>

            <p><b>Claim Date:</b> {claim.claim_date}</p>

            <p>
              <b>Fraud:</b>{" "}
              {claim.fraud_flag ? (
                <span className="text-red-600 font-bold">
                  Yes
                </span>
              ) : (
                <span className="text-green-600 font-bold">
                  No
                </span>
              )}
            </p>

            <p><b>Fraud Type:</b> {claim.fraud_type}</p>

          </div>

        </div>

        {/* Patient */}

        <div className="bg-white rounded-2xl shadow-lg p-8">

          <h2 className="text-3xl font-bold mb-6">
            Patient Information
          </h2>

          <div className="space-y-3 text-lg">

            <p><b>Name:</b> {claim.patient_name}</p>

            <p><b>Age:</b> {claim.age}</p>

            <p><b>Gender:</b> {claim.gender}</p>

            <p><b>State:</b> {claim.state}</p>

          </div>

        </div>

        {/* Hospital */}

        <div className="bg-white rounded-2xl shadow-lg p-8">

          <h2 className="text-3xl font-bold mb-6">
            Hospital Information
          </h2>

          <div className="space-y-3 text-lg">

            <p><b>Hospital:</b> {claim.hospital_name}</p>

            <p><b>City:</b> {claim.city}</p>

            <p><b>State:</b> {claim.hospital_state}</p>

            <p><b>Hospital Type:</b> {claim.hospital_type}</p>

            <p><b>Provider:</b> {claim.provider_name}</p>

            <p><b>Specialization:</b> {claim.specialization}</p>

          </div>

        </div>

        {/* Financial */}

        <div className="bg-white rounded-2xl shadow-lg p-8">

          <h2 className="text-3xl font-bold mb-6">
            Financial Information
          </h2>

          <div className="space-y-3 text-lg">

            <p>
              <b>Claim Amount:</b>{" "}
              ₹{Number(claim.claim_amount).toLocaleString()}
            </p>

            <p>
              <b>Paid Amount:</b>{" "}
              ₹{Number(claim.paid_amount).toLocaleString()}
            </p>

            <p><b>Insurance:</b> {claim.insurance_company}</p>

            <p><b>Diagnosis:</b> {claim.diagnosis}</p>

            <p><b>Procedure:</b> {claim.procedure_name}</p>

          </div>

        </div>

      </div>

    </div>
  );
}