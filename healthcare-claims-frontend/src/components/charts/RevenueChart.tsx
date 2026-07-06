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

import { getMonthlyRevenue } from "@/lib/api";

export default function RevenueChart() {

  const [data, setData] = useState([]);

  useEffect(() => {
    loadRevenue();
  }, []);

  const loadRevenue = async () => {
    const res = await getMonthlyRevenue();
    setData(res);
  };

  return (

    <div className="bg-white rounded-2xl shadow p-6">

      <h2 className="text-3xl font-bold mb-6">
        Monthly Revenue
      </h2>

      <ResponsiveContainer
        width="100%"
        height={350}
      >

        <AreaChart data={data}>

          <CartesianGrid strokeDasharray="3 3" />

          <XAxis dataKey="month" />

          <YAxis
            tickFormatter={(value) =>
              `₹${(value / 1000000).toFixed(0)}M`
            }
          />

          <Tooltip
            formatter={(value) => [
                `₹${Number(value).toLocaleString()}`,
                "Revenue",
            ]}
            />

          <Area
            type="monotone"
            dataKey="revenue"
            stroke="#2563eb"
            fill="#93c5fd"
          />

        </AreaChart>

      </ResponsiveContainer>

    </div>

  );

}