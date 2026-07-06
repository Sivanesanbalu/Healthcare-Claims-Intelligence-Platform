"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Search } from "lucide-react";
import { getProviders } from "@/lib/api";

export default function ProvidersPage() {
  const [providers, setProviders] = useState<any[]>([]);
  const [filtered, setFiltered] = useState<any[]>([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    loadProviders();
  }, []);

  const loadProviders = async () => {
    try {
      const data = await getProviders();
      setProviders(data);
      setFiltered(data);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    const result = providers.filter((p) =>
      `${p.provider_name} ${p.specialization} ${p.city} ${p.state}`
        .toLowerCase()
        .includes(search.toLowerCase())
    );

    setFiltered(result);
  }, [search, providers]);

  return (
    <main className="min-h-screen bg-slate-100 p-10">

      <div className="flex justify-between items-center mb-8">

        <h1 className="text-5xl font-bold">
          Providers
        </h1>

        <div className="relative w-96">

          <Search
            className="absolute left-3 top-3 text-gray-500"
            size={20}
          />

          <input
            type="text"
            placeholder="Search Provider..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full rounded-xl border pl-10 py-3"
          />

        </div>

      </div>

      <div className="bg-white rounded-2xl shadow-lg overflow-hidden">

        <table className="w-full">

          <thead className="bg-blue-600 text-white">

            <tr>

              <th className="p-4 text-left">Provider ID</th>

              <th className="p-4 text-left">Provider Name</th>

              <th className="p-4 text-left">Specialization</th>

              <th className="p-4 text-left">City</th>

              <th className="p-4 text-left">State</th>

              <th className="p-4 text-center">Action</th>

            </tr>

          </thead>

          <tbody>

            {filtered.map((provider) => (

              <tr
                key={provider.provider_id}
                className="border-b hover:bg-slate-50"
              >

                <td className="p-4">
                  {provider.provider_id}
                </td>

                <td className="p-4 font-semibold">
                  {provider.provider_name}
                </td>

                <td className="p-4">
                  {provider.specialization}
                </td>

                <td className="p-4">
                  {provider.city}
                </td>

                <td className="p-4">
                  {provider.state}
                </td>

                <td className="p-4 text-center">

                  <Link
                    href={`/providers/${provider.provider_id}`}
                    className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700"
                  >
                    View Analytics
                  </Link>

                </td>

              </tr>

            ))}

          </tbody>

        </table>

      </div>

    </main>
  );
}