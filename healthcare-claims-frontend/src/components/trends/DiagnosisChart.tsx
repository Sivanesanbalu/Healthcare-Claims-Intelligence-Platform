"use client";

import { useEffect, useState } from "react";
import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
} from "recharts";

import { getDiagnosis } from "@/lib/api";

export default function DiagnosisChart() {
  const [data, setData] = useState([]);

  useEffect(() => {
    getDiagnosis().then((res) => setData(res));
  }, []);

  return (
    <div className="bg-white rounded-2xl shadow p-6">

      <h2 className="text-3xl font-bold mb-6">
        Top Diagnosis
      </h2>

      <ResponsiveContainer width="100%" height={420}>

        <BarChart
          layout="vertical"
          data={data}
        >

          <CartesianGrid strokeDasharray="3 3" />

          <XAxis type="number" />

          <YAxis
            dataKey="diagnosis"
            type="category"
            width={170}
          />

          <Tooltip />

          <Bar
            dataKey="total"
            fill="#2563eb"
            radius={[0,6,6,0]}
          />

        </BarChart>

      </ResponsiveContainer>

    </div>
  );
}