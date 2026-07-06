"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import {
  Search,
  Bell,
  UserCircle2,
} from "lucide-react";

import { searchClaims } from "@/lib/api";

export default function Header() {
  const router = useRouter();

  const [query, setQuery] = useState("");
  const [results, setResults] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const handleSearch = async (
    e: React.ChangeEvent<HTMLInputElement>
  ) => {
    const value = e.target.value;

    setQuery(value);

    if (value.length < 2) {
      setResults([]);
      return;
    }

    try {
      setLoading(true);

      const data = await searchClaims(value);

      setResults(data);
    } catch (err) {
      console.log(err);
      setResults([]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <header className="sticky top-0 z-50 bg-white/80 backdrop-blur-xl border-b border-slate-200 shadow-sm">

      <div className="h-20 px-8 flex items-center justify-between">

        {/* Left */}

        <div className="flex items-center gap-5">

          <div className="relative w-[520px]">

            <Search
              className="absolute left-5 top-1/2 -translate-y-1/2 text-slate-400"
              size={20}
            />

            <input
              value={query}
              onChange={handleSearch}
              placeholder="Search Claims, Patients, Providers..."
              className="w-full rounded-2xl bg-slate-100 border border-transparent
              pl-14 pr-5 py-3.5
              text-[15px]
              transition-all
              focus:bg-white
              focus:border-blue-500
              focus:ring-4
              focus:ring-blue-100
              outline-none"
            />

            {loading && (
              <div className="absolute mt-3 w-full rounded-2xl bg-white shadow-xl border p-5">
                Searching...
              </div>
            )}

            {!loading && results.length > 0 && (

              <div className="absolute mt-3 w-full rounded-2xl bg-white border shadow-2xl overflow-hidden max-h-[450px] overflow-y-auto">

                {results.map((item, index) => (

                  <div
                    key={index}
                    onClick={() => {
                      router.push(`/claims/${item.claim_id}`);
                      setQuery("");
                      setResults([]);
                    }}
                    className="cursor-pointer border-b last:border-none p-5 hover:bg-blue-50 transition-all"
                  >

                    <div className="flex justify-between">

                      <div>

                        <h3 className="font-semibold text-slate-900">
                          {item.patient_name}
                        </h3>

                        <p className="text-sm text-slate-500">
                          {item.provider_name}
                        </p>

                        <p className="text-sm text-slate-500">
                          {item.hospital_name}
                        </p>

                      </div>

                      <div className="text-right">

                        <p className="font-bold text-blue-600">
                          ₹{item.claim_amount.toLocaleString()}
                        </p>

                        {item.fraud ? (
                          <span className="text-red-600 text-sm font-semibold">
                            High Risk
                          </span>
                        ) : (
                          <span className="text-green-600 text-sm font-semibold">
                            Normal
                          </span>
                        )}

                      </div>

                    </div>

                  </div>

                ))}

              </div>

            )}

          </div>

        </div>

        {/* Right */}

        <div className="flex items-center gap-5">

          <button
            className="relative h-11 w-11 rounded-xl bg-slate-100 hover:bg-blue-100 transition"
          >
            <Bell
              size={20}
              className="mx-auto text-slate-600"
            />

            <span
              className="absolute right-2 top-2 h-2.5 w-2.5 rounded-full bg-red-500"
            />
          </button>

          <div className="flex items-center gap-3">

            <div className="text-right">

              <p className="font-semibold text-slate-800">
                Healthcare Admin
              </p>

              <p className="text-sm text-slate-500">
                Claims Intelligence
              </p>

            </div>

            <UserCircle2
              size={42}
              className="text-blue-600"
            />

          </div>

        </div>

      </div>

    </header>
  );
}