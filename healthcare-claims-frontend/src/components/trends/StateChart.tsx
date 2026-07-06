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

import { getStateClaims } from "@/lib/api";

export default function StateChart() {
  const [data, setData] = useState([]);

  useEffect(() => {
    getStateClaims().then((res) => setData(res));
  }, []);

  return (
    <div className="bg-white rounded-2xl shadow p-6">

      <h2 className="text-3xl font-bold mb-6">
        State Wise Claims
      </h2>

      <ResponsiveContainer width="100%" height={420}>

        <BarChart data={data}>

          <CartesianGrid strokeDasharray="3 3" />

          <XAxis dataKey="state" />

          <YAxis />

          <Tooltip />

          <Bar
            dataKey="total"
            fill="#10b981"
            radius={[6,6,0,0]}
          />

        </BarChart>

      </ResponsiveContainer>

    </div>
  );
}