"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import {
  User,
  MapPin,
  Calendar,
  FileText,
  CheckCircle,
  Clock,
  XCircle,
  ShieldAlert,
  IndianRupee,
} from "lucide-react";

import { getPatient } from "@/lib/api";

export default function PatientPage() {
  const { id } = useParams();

  const [patient, setPatient] = useState<any>(null);

  useEffect(() => {
    if (id) {
      loadPatient();
    }
  }, [id]);

  const loadPatient = async () => {
    try {
      const res = await getPatient(id as string);
      setPatient(res);
    } catch (err) {
      console.error(err);
    }
  };

  if (!patient) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-100">
        <h1 className="text-3xl font-bold">
          Loading Patient...
        </h1>
      </div>
    );
  }

  const info = patient.patient;
  const analytics = patient.analytics;

  return (
    <main className="min-h-screen bg-slate-100 p-10">

      <h1 className="text-5xl font-bold mb-10">
        Patient Analytics
      </h1>

      {/* Patient Profile */}

      <div className="bg-white rounded-2xl shadow-lg p-8 mb-10">

        <h2 className="text-3xl font-bold mb-8">
          Patient Profile
        </h2>

        <div className="grid grid-cols-2 gap-6 text-lg">

          <div className="flex items-center gap-3">
            <User className="text-blue-600" />
            <span>
              <b>Name :</b> {info.patient_name}
            </span>
          </div>

          <div className="flex items-center gap-3">
            <Calendar className="text-green-600" />
            <span>
              <b>Age :</b> {info.age}
            </span>
          </div>

          <div className="flex items-center gap-3">
            <User className="text-purple-600" />
            <span>
              <b>Gender :</b> {info.gender}
            </span>
          </div>

          <div className="flex items-center gap-3">
            <MapPin className="text-red-600" />
            <span>
              <b>State :</b> {info.state}
            </span>
          </div>

        </div>

      </div>

      {/* KPI Cards */}

      <div className="grid grid-cols-3 gap-6">

        <div className="bg-white rounded-xl shadow-lg p-6">
          <FileText className="text-blue-600 mb-3" size={34} />
          <h3 className="text-gray-500">Total Claims</h3>
          <p className="text-4xl font-bold mt-2">
            {analytics.total_claims}
          </p>
        </div>

        <div className="bg-white rounded-xl shadow-lg p-6">
          <CheckCircle className="text-green-600 mb-3" size={34} />
          <h3 className="text-gray-500">Approved</h3>
          <p className="text-4xl font-bold mt-2">
            {analytics.approved}
          </p>
        </div>

        <div className="bg-white rounded-xl shadow-lg p-6">
          <Clock className="text-yellow-500 mb-3" size={34} />
          <h3 className="text-gray-500">Pending</h3>
          <p className="text-4xl font-bold mt-2">
            {analytics.pending}
          </p>
        </div>

        <div className="bg-white rounded-xl shadow-lg p-6">
          <XCircle className="text-red-600 mb-3" size={34} />
          <h3 className="text-gray-500">Rejected</h3>
          <p className="text-4xl font-bold mt-2">
            {analytics.rejected}
          </p>
        </div>

        <div className="bg-white rounded-xl shadow-lg p-6">
          <ShieldAlert className="text-red-700 mb-3" size={34} />
          <h3 className="text-gray-500">Fraud Claims</h3>
          <p className="text-4xl font-bold mt-2">
            {analytics.fraud_claims}
          </p>
        </div>

        <div className="bg-white rounded-xl shadow-lg p-6">
          <IndianRupee className="text-green-700 mb-3" size={34} />
          <h3 className="text-gray-500">Average Claim</h3>
          <p className="text-3xl font-bold mt-2">
            ₹{Number(analytics.average_claim).toLocaleString()}
          </p>
        </div>

      </div>

      {/* Total Claim Amount */}

      <div className="bg-white rounded-2xl shadow-lg mt-8 p-8">

        <h2 className="text-3xl font-bold mb-4">
          Total Claim Amount
        </h2>

        <p className="text-5xl font-bold text-green-600">
          ₹{Number(analytics.total_claim_amount).toLocaleString()}
        </p>

      </div>

      {/* Approval Rate */}

      <div className="bg-white rounded-2xl shadow-lg mt-8 p-8">

        <h2 className="text-3xl font-bold mb-5">
          Approval Rate
        </h2>

        <div className="w-full bg-gray-200 rounded-full h-7">

          <div
            className="bg-green-600 h-7 rounded-full flex items-center justify-center text-white font-bold"
            style={{
              width: `${analytics.approval_rate}%`,
            }}
          >
            {analytics.approval_rate}%
          </div>

        </div>

      </div>

    </main>
  );
}