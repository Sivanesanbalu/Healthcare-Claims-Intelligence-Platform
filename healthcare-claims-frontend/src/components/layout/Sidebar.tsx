"use client";

import { useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";

import {
  Menu,
  X,
  LayoutDashboard,
  Users,
  Building2,
  UserRound,
  ShieldAlert,
  TrendingUp,
  BrainCircuit,
  Settings,
  ChevronRight,
} from "lucide-react";

const menuItems = [
  {
    title: "Dashboard",
    href: "/dashboard",
    icon: LayoutDashboard,
  },
  {
    title: "Providers",
    href: "/providers",
    icon: Users,
  },
  {
    title: "Hospitals",
    href: "/hospitals",
    icon: Building2,
  },
  {
    title: "Patients",
    href: "/patients",
    icon: UserRound,
  },
  {
    title: "Fraud",
    href: "/fraud",
    icon: ShieldAlert,
  },
  {
    title: "Trends",
    href: "/trends",
    icon: TrendingUp,
  },
  {
    title: "Prediction",
    href: "/prediction",
    icon: BrainCircuit,
  },
  {
    title: "Settings",
    href: "/settings",
    icon: Settings,
  },
];

export default function Sidebar() {
  const pathname = usePathname();

  const [open, setOpen] = useState(false);

  return (
    <>
      {/* Left Hover Trigger */}

      <div
        className="fixed left-0 top-0 h-screen w-5 z-40"
        onMouseEnter={() => setOpen(true)}
      />

      {/* Hamburger */}

      <button
        onClick={() => setOpen(!open)}
        className="fixed left-5 top-5 z-50 h-12 w-12 rounded-2xl bg-white shadow-xl border border-slate-200 flex items-center justify-center hover:scale-105 transition"
      >
        {open ? <X size={22} /> : <Menu size={22} />}
      </button>

      {/* Blur */}

      {open && (
        <div
          className="fixed inset-0 bg-black/20 backdrop-blur-sm z-30"
          onClick={() => setOpen(false)}
        />
      )}

      {/* Sidebar */}

      <aside
        onMouseLeave={() => setOpen(false)}
        className={`fixed left-0 top-0 z-40 h-screen w-72
        bg-gradient-to-b
        from-slate-950
        via-slate-900
        to-slate-800
        text-white
        shadow-2xl
        transition-all
        duration-300
        ${
          open
            ? "translate-x-0"
            : "-translate-x-full"
        }`}
      >
        {/* Logo */}

        <div className="border-b border-slate-700 py-8">

          <div className="flex items-center gap-4 px-6">

            <div
              className="h-14 w-14 rounded-2xl
              bg-gradient-to-br
              from-cyan-500
              via-blue-600
              to-indigo-700
              flex
              items-center
              justify-center
              text-2xl
              shadow-xl"
            >
              🏥
            </div>

            <div>

              <h1 className="font-bold text-xl tracking-wide">
                ClaimVision AI
              </h1>

              <p className="text-slate-400 text-sm">
                Healthcare Intelligence
              </p>

            </div>

          </div>

        </div>

        {/* Navigation */}

        <div className="px-5 mt-8">

          <p className="text-xs uppercase tracking-[0.25em] text-slate-500 mb-5 px-4">
            Navigation
          </p>

          <nav className="space-y-2">

            {menuItems.map((item) => {

              const Icon = item.icon;

              const active =
                pathname === item.href ||
                pathname.startsWith(item.href + "/");

              return (

                <Link
                  key={item.href}
                  href={item.href}
                  className={`relative flex items-center gap-4 rounded-2xl px-4 py-3 transition-all duration-300 group overflow-hidden

                  ${
                    active
                      ? "bg-gradient-to-r from-cyan-500 to-blue-600 shadow-xl scale-[1.02]"
                      : "hover:bg-slate-800 hover:translate-x-2"
                  }`}
                >
                  {active && (
                    <div className="absolute left-0 top-3 bottom-3 w-1 rounded-r-full bg-white" />
                  )}

                  <div
                    className={`h-10 w-10 rounded-xl flex items-center justify-center transition

                    ${
                      active
                        ? "bg-white/20"
                        : "bg-slate-800 group-hover:bg-slate-700"
                    }`}
                  >
                    <Icon
                      size={20}
                      className={
                        active
                          ? "text-white"
                          : "text-slate-300"
                      }
                    />
                  </div>

                  <span className="font-medium flex-1">
                    {item.title}
                  </span>

                  <ChevronRight
                    size={16}
                    className={`transition

                    ${
                      active
                        ? "opacity-100"
                        : "opacity-0 group-hover:opacity-100"
                    }`}
                  />

                </Link>

              );

            })}

          </nav>

        </div>

        {/* Bottom User Card */}

        <div className="absolute bottom-6 left-5 right-5">

          <div className="rounded-2xl border border-slate-700 bg-slate-800/80 backdrop-blur-xl p-5">

            <div className="flex items-center gap-4">

              <div
                className="h-14 w-14 rounded-full
                bg-gradient-to-br
                from-cyan-500
                to-blue-700
                flex
                items-center
                justify-center
                font-bold
                text-lg
                shadow-lg"
              >
                S
              </div>

              <div>

                <h3 className="font-semibold">
                  Sivanesan
                </h3>

                <p className="text-sm text-slate-400">
                  AI Engineer
                </p>

              </div>

            </div>

            <div className="mt-5 flex items-center justify-between">

              <span className="text-xs text-slate-500">
                Version 2.0
              </span>

              <span className="rounded-full bg-emerald-500/20 px-3 py-1 text-xs font-semibold text-emerald-400">
                ● Online
              </span>

            </div>

          </div>

        </div>

      </aside>
    </>
  );
}