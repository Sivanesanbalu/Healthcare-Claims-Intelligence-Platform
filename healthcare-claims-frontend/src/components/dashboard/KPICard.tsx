import { ReactNode } from "react";
import { ArrowUpRight } from "lucide-react";

interface KPICardProps {
  title: string;
  value: number | string;
  subtitle: string;
  icon: ReactNode;
  color: string;
}

export default function KPICard({
  title,
  value,
  subtitle,
  icon,
  color,
}: KPICardProps) {
  return (
    <div
      className="
      relative
      overflow-hidden
      rounded-3xl
      border
      border-slate-200
      bg-white/90
      backdrop-blur-xl
      shadow-lg
      hover:shadow-2xl
      hover:-translate-y-1
      transition-all
      duration-300
      p-7
      "
    >
      {/* Background Decoration */}

      <div
        className="
        absolute
        -right-10
        -top-10
        h-40
        w-40
        rounded-full
        bg-blue-100/40
        blur-3xl
        "
      />

      <div className="relative flex justify-between items-start">

        {/* Left */}

        <div>

          <p className="text-sm font-semibold uppercase tracking-wider text-slate-500">
            {title}
          </p>

          <h2 className="mt-4 text-5xl font-extrabold tracking-tight text-slate-900">
            {Number(value).toLocaleString()}
          </h2>

          <div className="mt-5 flex items-center gap-2">

            <span
              className="
              flex
              items-center
              gap-1
              rounded-full
              bg-green-100
              px-3
              py-1
              text-xs
              font-semibold
              text-green-700
              "
            >
              <ArrowUpRight size={14} />
              Live
            </span>

            <span className="text-sm text-slate-500">
              {subtitle}
            </span>

          </div>

        </div>

        {/* Icon */}

        <div
          className={`
          h-16
          w-16
          rounded-2xl
          flex
          items-center
          justify-center
          shadow-lg
          ${color}
          `}
        >
          {icon}
        </div>

      </div>
    </div>
  );
}