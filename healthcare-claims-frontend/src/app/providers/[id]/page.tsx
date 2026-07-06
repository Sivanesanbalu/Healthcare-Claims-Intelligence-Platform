"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import {
  User,
  Stethoscope,
  MapPin,
  FileText,
  CheckCircle,
  Clock,
  XCircle,
  ShieldAlert,
  IndianRupee,
} from "lucide-react";

import { getProvider } from "@/lib/api";

export default function ProviderPage() {

  const { id } = useParams();

  const [provider, setProvider] = useState<any>(null);

  useEffect(() => {
    if (id) {
      loadProvider();
    }
  }, [id]);

  const loadProvider = async () => {
    const res = await getProvider(id as string);
    setProvider(res);
  };

  if (!provider) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-100">
        <h1 className="text-3xl font-bold">
          Loading Provider...
        </h1>
      </div>
    );
  }

  const info = provider.provider;
  const analytics = provider.analytics;

  return (
    <main className="min-h-screen bg-slate-100 p-10">

      <h1 className="text-5xl font-bold mb-10">
        Provider Analytics
      </h1>

      {/* Provider Information */}

      <div className="bg-white rounded-2xl shadow-lg p-8 mb-10">

        <h2 className="text-3xl font-bold mb-8">
          Provider Profile
        </h2>

        <div className="grid grid-cols-2 gap-6 text-lg">

          <div className="flex items-center gap-3">
            <User className="text-blue-600" />
            <span>
              <b>Name :</b> {info.provider_name}
            </span>
          </div>

          <div className="flex items-center gap-3">
            <Stethoscope className="text-green-600" />
            <span>
              <b>Specialization :</b> {info.specialization}
            </span>
          </div>

          <div className="flex items-center gap-3">
            <MapPin className="text-red-600" />
            <span>
              <b>City :</b> {info.city}
            </span>
          </div>

          <div className="flex items-center gap-3">
            <MapPin className="text-purple-600" />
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

          <h3 className="text-gray-500">
            Total Claims
          </h3>

          <p className="text-4xl font-bold mt-2">
            {analytics.total_claims}
          </p>

        </div>

        <div className="bg-white rounded-xl shadow-lg p-6">

          <CheckCircle className="text-green-600 mb-3" size={34} />

          <h3 className="text-gray-500">
            Approved
          </h3>

          <p className="text-4xl font-bold mt-2">
            {analytics.approved}
          </p>

        </div>

        <div className="bg-white rounded-xl shadow-lg p-6">

          <Clock className="text-yellow-500 mb-3" size={34} />

          <h3 className="text-gray-500">
            Pending
          </h3>

          <p className="text-4xl font-bold mt-2">
            {analytics.pending}
          </p>

        </div>

        <div className="bg-white rounded-xl shadow-lg p-6">

          <XCircle className="text-red-600 mb-3" size={34} />

          <h3 className="text-gray-500">
            Rejected
          </h3>

          <p className="text-4xl font-bold mt-2">
            {analytics.rejected}
          </p>

        </div>

        <div className="bg-white rounded-xl shadow-lg p-6">

          <ShieldAlert className="text-red-700 mb-3" size={34} />

          <h3 className="text-gray-500">
            Fraud Claims
          </h3>

          <p className="text-4xl font-bold mt-2">
            {analytics.fraud_claims}
          </p>

        </div>

        <div className="bg-white rounded-xl shadow-lg p-6">

          <IndianRupee className="text-green-700 mb-3" size={34} />

          <h3 className="text-gray-500">
            Average Claim
          </h3>

          <p className="text-3xl font-bold mt-2">
            ₹{Number(analytics.average_claim).toLocaleString()}
          </p>

        </div>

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