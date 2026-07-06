"use client";

import { useEffect, useState } from "react";
import {
  ResponsiveContainer,
  PieChart,
  Pie,
  Tooltip,
  Legend,
  Cell,
} from "recharts";

import { getClaimStatus } from "@/lib/api";

const COLORS = [
  "#22c55e",
  "#f59e0b",
  "#ef4444",
];

export default function ClaimStatusChart() {
  const [data, setData] = useState([]);

  useEffect(() => {
    getClaimStatus().then((res) => {
      setData(res);
    });
  }, []);

  return (
    <div className="bg-white rounded-2xl shadow p-6">

      <h2 className="text-3xl font-bold mb-6">
        Claim Status
      </h2>

      <ResponsiveContainer width="100%" height={350}>

        <PieChart>

          <Pie
            data={data}
            dataKey="total"
            nameKey="status"
            outerRadius={120}
            label
          >

            {data.map((entry: any, index) => (
              <Cell
                key={index}
                fill={COLORS[index % COLORS.length]}
              />
            ))}

          </Pie>

          <Tooltip />

          <Legend />

        </PieChart>

      </ResponsiveContainer>

    </div>
  );
}