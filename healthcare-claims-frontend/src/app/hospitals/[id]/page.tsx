"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import {
  Building2,
  MapPin,
  FileText,
  CheckCircle,
  Clock,
  XCircle,
  ShieldAlert,
  IndianRupee,
} from "lucide-react";

import { getHospital } from "@/lib/api";

export default function HospitalPage() {

  const { id } = useParams();

  const [hospital, setHospital] = useState<any>(null);

  useEffect(() => {
    if (id) {
      loadHospital();
    }
  }, [id]);

  const loadHospital = async () => {
    const res = await getHospital(id as string);
    setHospital(res);
  };

  if (!hospital) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <h1 className="text-3xl font-bold">
          Loading Hospital...
        </h1>
      </div>
    );
  }

  const info = hospital.hospital;
  const analytics = hospital.analytics;

  return (
    <main className="min-h-screen bg-slate-100 p-10">

      <h1 className="text-5xl font-bold mb-10">
        Hospital Analytics
      </h1>

      <div className="bg-white rounded-2xl shadow-lg p-8 mb-10">

        <h2 className="text-3xl font-bold mb-8">
          Hospital Profile
        </h2>

        <div className="grid grid-cols-2 gap-6 text-lg">

          <div className="flex items-center gap-3">
            <Building2 className="text-blue-600"/>
            <span>
              <b>Name :</b> {info.hospital_name}
            </span>
          </div>

          <div className="flex items-center gap-3">
            <Building2 className="text-green-600"/>
            <span>
              <b>Type :</b> {info.hospital_type}
            </span>
          </div>

          <div className="flex items-center gap-3">
            <MapPin className="text-red-600"/>
            <span>
              <b>City :</b> {info.city}
            </span>
          </div>

          <div className="flex items-center gap-3">
            <MapPin className="text-purple-600"/>
            <span>
              <b>State :</b> {info.state}
            </span>
          </div>

        </div>

      </div>

      <div className="grid grid-cols-3 gap-6">

        <Card title="Total Claims" value={analytics.total_claims} icon={<FileText className="text-blue-600"/>}/>

        <Card title="Approved" value={analytics.approved} icon={<CheckCircle className="text-green-600"/>}/>

        <Card title="Pending" value={analytics.pending} icon={<Clock className="text-yellow-500"/>}/>

        <Card title="Rejected" value={analytics.rejected} icon={<XCircle className="text-red-600"/>}/>

        <Card title="Fraud Claims" value={analytics.fraud_claims} icon={<ShieldAlert className="text-red-700"/>}/>

        <Card
          title="Average Claim"
          value={`₹${Number(analytics.average_claim).toLocaleString()}`}
          icon={<IndianRupee className="text-green-700"/>}
        />

      </div>

      <div className="bg-white rounded-2xl shadow-lg mt-8 p-8">

        <h2 className="text-3xl font-bold mb-5">
          Approval Rate
        </h2>

        <div className="w-full bg-gray-200 rounded-full h-8">

          <div
            className="bg-green-600 h-8 rounded-full flex justify-center items-center text-white font-bold"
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

function Card({title,value,icon}:any){

  return(

    <div className="bg-white rounded-xl shadow-lg p-6">

      <div className="mb-4">
        {icon}
      </div>

      <h3 className="text-gray-500">
        {title}
      </h3>

      <p className="text-4xl font-bold mt-2">
        {value}
      </p>

    </div>

  )

}