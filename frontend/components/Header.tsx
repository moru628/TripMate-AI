import { Compass } from "lucide-react";

export default function Header() {
  return (
    <header className="no-print border-b border-[#e1e7df]">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">

        <div className="flex items-center gap-3">

          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#254e3e] text-white">
            <Compass size={23} />
          </div>

          <span className="text-2xl font-bold tracking-tight text-[#254e3e]">
            TripMate
            <span className="text-[#93ad92]">.</span>
          </span>

        </div>

        <span className="hidden text-sm text-[#728176] sm:block">
          Your AI travel companion
        </span>

      </div>
    </header>
  );
}