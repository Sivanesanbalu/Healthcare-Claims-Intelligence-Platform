"use client";

import { useEffect, useState } from "react";
import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
} from "recharts";

import { getMonthlyClaims } from "@/lib/api";

export default function MonthlyClaimsChart() {
  const [data, setData] = useState([]);

  useEffect(() => {
    getMonthlyClaims().then((res) => {
      setData(res);
    });
  }, []);

  return (
    <div className="bg-white rounded-2xl shadow p-6">

      <h2 className="text-3xl font-bold mb-6">
        Monthly Claims
      </h2>

      <ResponsiveContainer width="100%" height={380}>

        <LineChart data={data}>

          <CartesianGrid strokeDasharray="4 4" />

          <XAxis dataKey="month" />

          <YAxis />

          <Tooltip />

          <Line
            type="monotone"
            dataKey="claims"
            stroke="#2563eb"
            strokeWidth={4}
          />

        </LineChart>

      </ResponsiveContainer>

    </div>
  );
}