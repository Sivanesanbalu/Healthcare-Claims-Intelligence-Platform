"use client";

import { useState } from "react";
import { predictFraud } from "@/lib/api";

export default function PredictionForm() {
  const [form, setForm] = useState({
    claim_amount: "",
    paid_amount: "",
    age: "",
    length_of_stay: "",
  });

  const [result, setResult] = useState<{
    prediction: string;
    risk_score: number;
  } | null>(null);

  const [loading, setLoading] = useState(false);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handlePredict = async () => {
    try {
      setLoading(true);

      const response = await predictFraud({
        claim_amount: Number(form.claim_amount),
        paid_amount: Number(form.paid_amount),
        age: Number(form.age),
        length_of_stay: Number(form.length_of_stay),
      });

      setResult(response);
    } catch (error) {
      console.error(error);
      alert("Prediction Failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="grid grid-cols-3 gap-8">
      {/* Left Panel */}
      <div className="col-span-2 bg-white rounded-2xl shadow p-8">
        <h2 className="text-3xl font-bold mb-8">
          Claim Details
        </h2>

        <div className="grid grid-cols-2 gap-6">
          <input
            type="number"
            name="claim_amount"
            placeholder="Claim Amount"
            value={form.claim_amount}
            onChange={handleChange}
            className="border rounded-xl p-4"
          />

          <input
            type="number"
            name="paid_amount"
            placeholder="Paid Amount"
            value={form.paid_amount}
            onChange={handleChange}
            className="border rounded-xl p-4"
          />

          <input
            type="number"
            name="age"
            placeholder="Patient Age"
            value={form.age}
            onChange={handleChange}
            className="border rounded-xl p-4"
          />

          <input
            type="number"
            name="length_of_stay"
            placeholder="Length of Stay"
            value={form.length_of_stay}
            onChange={handleChange}
            className="border rounded-xl p-4"
          />
        </div>

        <button
          onClick={handlePredict}
          disabled={loading}
          className="mt-8 w-full bg-blue-600 text-white rounded-xl py-4 text-xl font-bold hover:bg-blue-700 transition disabled:bg-gray-400"
        >
          {loading ? "Predicting..." : "Predict Fraud"}
        </button>
      </div>

      {/* Right Panel */}
      <div className="bg-white rounded-2xl shadow p-8">
        <h2 className="text-3xl font-bold mb-8">
          Prediction Result
        </h2>

        {!result ? (
          <div className="text-center mt-10">
            <div className="text-7xl">🤖</div>

            <h3 className="mt-6 text-3xl font-bold">
              Waiting...
            </h3>

            <p className="mt-4 text-gray-500">
              Fill the form and click
              <br />
              Predict Fraud
            </p>
          </div>
        ) : (
          <div className="text-center mt-10">
            <div className="text-6xl">
              {result.prediction === "High Risk" ? "🔴" : "🟢"}
            </div>

            <h3 className="mt-6 text-4xl font-bold">
              {result.prediction}
            </h3>

            <div className="mt-8">
              <p className="text-gray-500 text-lg">
                Risk Score
              </p>

              <div className="text-6xl font-bold text-blue-600 mt-2">
                {result.risk_score}%
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}