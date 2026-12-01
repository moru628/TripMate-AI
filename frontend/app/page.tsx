"use client";

import { useState } from "react";
import { LoaderCircle, AlertCircle } from "lucide-react";

import Header from "@/components/Header";
import TravelInput from "@/components/TravelInput";
import TravelPlan from "@/components/TravelPlan";

import { generateTravelPlan } from "@/lib/api";

import type { TravelResponse } from "@/types/travel";

export default function Home() {

  const [query, setQuery] = useState("");

  const [loading, setLoading] = useState(false);

  const [error, setError] = useState("");

  const [plan, setPlan] =
    useState<TravelResponse | null>(null);

  async function handleGeneratePlan() {

    const userInput = query.trim();

    if (!userInput || loading) return;

    setLoading(true);
    setError("");
    setPlan(null);

    try {

      const response = await generateTravelPlan({
        user_input: userInput,
        thread_id: null,
      });

      setPlan(response);

    } catch (err) {

      setError(
        err instanceof Error
          ? err.message
          : "Something went wrong. Please try again."
      );

    } finally {

      setLoading(false);

    }
  }

  return (
    <main className="min-h-screen bg-[#f7f8f4]">

      <Header />

      <TravelInput
        query={query}
        onQueryChange={setQuery}
        onGenerate={handleGeneratePlan}
        loading={loading}
      />

      {/* Loading 状态 */}
      {loading && (
        <div
          role="status"
          className="mx-auto max-w-3xl px-6 py-12"
        >

          <div className="rounded-2xl border border-[#e1e7df] bg-white p-10 text-center">

            <LoaderCircle
              size={36}
              className="mx-auto mb-5 animate-spin text-[#55715c]"
            />

            <h2 className="text-xl font-semibold text-[#254e3e]">
              Planning your adventure...
            </h2>

            <p className="mt-3 text-sm leading-6 text-[#859387]">
              TripMate is searching for travel information
              and preparing your personalized itinerary.
            </p>

            <p className="mt-4 text-xs text-[#a1aca0]">
              This may take a little while.
            </p>

          </div>
        </div>
      )}

      {/* Error 状态 */}
      {error && (
        <div
          role="alert"
          className="mx-auto mb-8 flex max-w-3xl items-start gap-3 rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-700"
        >
          <AlertCircle size={18} className="shrink-0" />
          {error}
        </div>
      )}

      {/* 旅游计划 */}
      {plan && !loading && (
         <TravelPlan plan={plan} />
      )}

      <footer className="no-print py-8 text-center text-xs text-[#96a294]">
        tripMate. — Made for curious travellers.
      </footer>

    </main>
  );
}