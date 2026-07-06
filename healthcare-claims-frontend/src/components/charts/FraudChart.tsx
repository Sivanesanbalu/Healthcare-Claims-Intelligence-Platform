"use client";

import { useEffect, useState } from "react";
import {
  ResponsiveContainer,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
} from "recharts";

import { getFraudTrend } from "@/lib/api";

export default function FraudChart() {

  const [data, setData] = useState([]);

  useEffect(() => {
    loadFraudTrend();
  }, []);

  const loadFraudTrend = async () => {
    const res = await getFraudTrend();
    setData(res);
  };

  return (

    <div className="bg-white rounded-2xl shadow p-6">

      <h2 className="text-3xl font-bold mb-6">
        Fraud Trend
      </h2>

      <ResponsiveContainer
        width="100%"
        height={350}
      >

        <AreaChart data={data}>

          <CartesianGrid strokeDasharray="3 3" />

          <XAxis dataKey="month" />

          <YAxis />

          <Tooltip
            formatter={(value) => [
              Number(value).toLocaleString(),
              "Fraud Claims",
            ]}
          />

          <Area
            type="monotone"
            dataKey="fraud"
            stroke="#ef4444"
            fill="#fecaca"
          />

        </AreaChart>

      </ResponsiveContainer>

    </div>

  );

}