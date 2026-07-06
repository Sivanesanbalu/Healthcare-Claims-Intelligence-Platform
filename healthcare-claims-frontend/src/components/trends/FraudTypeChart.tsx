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

import { getFraudTypes } from "@/lib/api";

const COLORS = [
  "#ef4444",
  "#f97316",
  "#facc15",
  "#3b82f6",
];

export default function FraudTypeChart() {
  const [data, setData] = useState([]);

  useEffect(() => {
    getFraudTypes().then((res) => {
      setData(res);
    });
  }, []);

  return (
    <div className="bg-white rounded-2xl shadow p-6">

      <h2 className="text-3xl font-bold mb-6">
        Fraud Types
      </h2>

      <ResponsiveContainer width="100%" height={350}>

        <PieChart>

          <Pie
            data={data}
            dataKey="total"
            nameKey="fraud_type"
            innerRadius={70}
            outerRadius={120}
            paddingAngle={3}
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