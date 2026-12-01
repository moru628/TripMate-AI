"use client";

import type { FormEvent } from "react";
import {
  ArrowUpRight,
  Sparkles,
  LoaderCircle,
} from "lucide-react";

interface TravelInputProps {
  query: string;
  onQueryChange: (value: string) => void;
  onGenerate: () => void;
  loading: boolean;
}

const QUICK_PROMPTS = [
  {
    label: "🇯🇵 Japan trip",
    value: "Plan a 7-day trip to Japan.",
  },
  {
    label: "🇦🇪 Dubai trip",
    value: "Plan a 5-day trip to Dubai.",
  },
  {
    label: "🇨🇳 China trip",
    value: "Plan a 7-day trip to China.",
  },
  {
    label: "🌍 Global trip",
    value: "Recommend destinations for a global trip.",
  },
];

export default function TravelInput({
  query,
  onQueryChange,
  onGenerate,
  loading,
}: TravelInputProps) {

  function handleSubmit(
    event: FormEvent<HTMLFormElement>
  ) {
    event.preventDefault();

    if (!query.trim() || loading) return;

    onGenerate();
  }

  return (
    <section className="no-print mx-auto max-w-4xl px-6 pb-10 pt-16 text-center sm:pt-24">

      <div className="mb-5 flex items-center justify-center gap-2 text-xs font-semibold uppercase tracking-[0.2em] text-[#748d78]">
        <Sparkles size={15} />
        Your journey, thoughtfully planned
      </div>

      <h1 className="font-serif text-5xl leading-tight tracking-tight text-[#254e3e] sm:text-7xl">
        Your next adventure
        <br />
        starts here.
      </h1>

      <p className="mx-auto mt-6 max-w-xl text-base leading-7 text-[#778379]">
        Tell us where you dream of going.
        TripMate creates personalized travel plans,
        from flights and hotels to daily itineraries
        and estimated budgets.
      </p>

      {/* 用户输入框 */}
      <form
        onSubmit={handleSubmit}
        className="mt-10 rounded-2xl border border-[#dce5d9] bg-white p-4 text-left shadow-sm"
      >

        <textarea
          value={query}
          onChange={(event) =>
            onQueryChange(event.target.value)
          }
          placeholder="Where would you like to go? Tell us your destination, departure city, dates and budget..."
          maxLength={3000}
          disabled={loading}
          className="min-h-28 w-full resize-y bg-transparent p-3 text-base leading-7 text-[#294436] outline-none placeholder:text-[#a0aaa0]"
        />

        <div className="flex flex-wrap items-center justify-between gap-3 px-2 pb-1">

          <span className="flex items-center gap-2 text-xs text-[#859387]">
            <Sparkles size={14} />
            Powered by AI
          </span>

          <button
            type="submit"
            disabled={!query.trim() || loading}
            className="flex items-center justify-center gap-2 rounded-xl bg-[#254e3e] px-5 py-3 text-sm font-medium text-white transition hover:bg-[#36634e] disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? (
              <>
                <LoaderCircle
                  size={18}
                  className="animate-spin"
                />
                Generating...
              </>
            ) : (
              <>
                Generate plan
                <ArrowUpRight size={18} />
              </>
            )}
          </button>

        </div>
      </form>

      {/* 快捷输入 */}
      <div className="mt-6 flex flex-wrap justify-center gap-3">

        {QUICK_PROMPTS.map((prompt) => (
          <button
            key={prompt.label}
            type="button"
            disabled={loading}
            onClick={() => onQueryChange(prompt.value)}
            className="rounded-full border border-[#dce5d9] px-4 py-2 text-sm text-[#55715c] transition hover:border-[#8aa78d] hover:bg-[#eaf0e7] disabled:opacity-50"
          >
            {prompt.label}
          </button>
        ))}

      </div>

    </section>
  );
}