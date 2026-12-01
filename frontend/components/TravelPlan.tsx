"use client";

import { useMemo, useState, useRef } from "react";
import {
  Copy,
  Check,
  Download,
  Plane,
  Hotel,
  CalendarDays,
  Wallet,
  Compass,
  Lightbulb,
  FileText,
  Plus,
  Minus,
  LoaderCircle,
} from "lucide-react";

import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

import { parseTravelPlan } from "@/lib/parseTravelPlan";

import TripSummaryCard from "./TripSummaryCard";
import type { TravelResponse } from "@/types/travel";

interface TravelPlanProps {
  plan: TravelResponse;
}

const SECTION_ICONS = {
  summary: Compass,
  flights: Plane,
  hotels: Hotel,
  itinerary: CalendarDays,
  budget: Wallet,
  recommendations: Lightbulb,
};

export default function TravelPlan({ plan }: TravelPlanProps) {
  const [copied, setCopied] = useState(false);
  const [copyError, setCopyError] = useState("");
  const [collapsedSections, setCollapsedSections] = useState<
    Record<string, boolean>
  >({});

  const planRef = useRef<HTMLElement>(null);
  const [exporting, setExporting] = useState(false);
  const [exportError, setExportError] = useState("");

  const { answer, trip_summary } = plan;

  const { title, sections, preamble } = useMemo(
    () => parseTravelPlan(answer),
    [answer],
  );

  function toggleSection(sectionKey: string) {
    setCollapsedSections((prev) => ({
      ...prev,
      [sectionKey]: !prev[sectionKey],
    }));
  }

  // 复制完整的 Markdown 回复
  async function handleCopy() {
    try {
      await navigator.clipboard.writeText(answer);

      setCopied(true);
      setCopyError("");

      window.setTimeout(() => {
        setCopied(false);
      }, 2000);
    } catch {
      setCopyError("Unable to copy. Please select and copy the text manually.");
    }
  }

  // 导出 PDF
  async function handleExportPDF() {
    const element = planRef.current;

    if (!element || exporting) return;

    setExporting(true);
    setExportError("");

    let exportElement: HTMLElement | null = null;

    try {
      // 动态导入，避免 Next.js 服务端渲染问题
      const { default: html2pdf } = await import("html2pdf.js");

      // 复制旅行计划 DOM，不影响当前页面
      exportElement = element.cloneNode(true) as HTMLElement;

      // 移除不需要导出到 PDF 的元素
      exportElement.querySelectorAll(".no-print").forEach((node) => {
        node.remove();
      });

      // 恢复所有被折叠的 Section
      exportElement.querySelectorAll(".hidden").forEach((node) => {
        node.classList.remove("hidden");
      });

      // 避免表格滚动容器裁切内容
      exportElement
        .querySelectorAll<HTMLElement>(".table-scroll")
        .forEach((node) => {
          node.style.overflow = "visible";
        });

      exportElement.style.width = "100%";
      exportElement.style.maxWidth = "none";
      exportElement.style.padding = "0";
      exportElement.style.backgroundColor = "#ffffff";

      // 临时挂载到页面外部，确保能够计算样式
      const container = document.createElement("div");

      container.style.position = "absolute";
      container.style.left = "-10000px";
      container.style.top = "0";
      container.style.width = "190mm";

      container.appendChild(exportElement);
      document.body.appendChild(container);

      try {
        const options = {
          margin: 10,

          filename: `${title.replace(/[\\/:*?"<>|]/g, "-")}.pdf`,

          image: {
            type: "jpeg" as const,
            quality: 0.98,
          },

          html2canvas: {
            scale: 2,
            useCORS: true,
            backgroundColor: "#ffffff",
          },

          jsPDF: {
            unit: "mm" as const,
            format: "a4" as const,
            orientation: "portrait" as const,
          },

          pagebreak: {
            mode: ["css", "legacy"],
            avoid: ["tr", "h2", "h3"],
          },
        };

        await html2pdf().set(options).from(exportElement).save();
      } finally {
        container.remove();
      }
    } catch (error) {
      console.error("PDF export failed:", error);

      setExportError("Unable to export PDF. Please try again.");
    } finally {
      setExporting(false);
    }
  }

  return (
    <section
      ref={planRef}
      id="travel-plan"
      className="mx-auto max-w-6xl px-6 pb-16"
    >
      {/* Plan 标题和操作按钮 */}
      <div className="mb-8 flex flex-wrap items-center justify-between gap-4">
        <div>
          <p className="mb-2 text-xs font-semibold uppercase tracking-widest text-[#859b86]">
            Your personalized itinerary
          </p>

          <h2 className="text-3xl font-semibold tracking-tight text-[#254e3e]">
            {title}
          </h2>
        </div>

        <div className="no-print flex flex-wrap gap-3">
          <button
            onClick={handleCopy}
            className="flex items-center gap-2 rounded-lg border border-[#dce5d9] bg-white px-4 py-2.5 text-sm text-[#42614a] hover:bg-[#eef3eb]"
          >
            {copied ? <Check size={17} /> : <Copy size={17} />}

            {copied ? "Copied!" : "Copy"}
          </button>

          <button
            onClick={handleExportPDF}
            disabled={exporting}
            className="flex items-center gap-2 rounded-lg bg-[#254e3e] px-4 py-2.5 text-sm text-white hover:bg-[#36634e] disabled:cursor-not-allowed disabled:opacity-60"
          >
            {exporting ? (
              <LoaderCircle size={17} className="animate-spin" />
            ) : (
              <Download size={17} />
            )}

            {exporting ? "Exporting..." : "Export PDF"}
          </button>
        </div>
      </div>

      {copyError && (
        <p role="alert" className="no-print mb-4 text-sm text-red-600">
          {copyError}
        </p>
      )}
      {exportError && (
        <p role="alert" className="no-print mb-4 text-sm text-red-600">
          {exportError}
        </p>
      )}
      {/* 模块导航 */}
      <nav className="no-print mb-8 flex flex-wrap gap-2">
        {sections.map((section, index) => (
          <a
            key={`${section.id}-${index}`}
            href={`#plan-${section.id}-${index}`}
            className="rounded-full border border-[#dce5d9] bg-white px-4 py-2 text-xs font-medium text-[#55715c] hover:bg-[#eaf0e7]"
          >
            {section.title}
          </a>
        ))}
      </nav>

      {preamble && (
        <div className="markdown-content mb-6">
          <ReactMarkdown remarkPlugins={[remarkGfm]}>{preamble}</ReactMarkdown>
        </div>
      )}

      {/* 六个模块 */}
      <div className="space-y-6">
        {sections.map((section, index) => {
          const sectionKey = `${section.id}-${index}`;

          const isCollapsed = collapsedSections[sectionKey] ?? false;

          const Icon =
            SECTION_ICONS[section.id as keyof typeof SECTION_ICONS] || FileText;

          return (
            <article
              key={sectionKey}
              id={`plan-${sectionKey}`}
              className="plan-card scroll-mt-8 rounded-2xl border border-[#e1e7df] bg-white p-6 shadow-sm sm:p-8"
            >
              {/* Section 标题 */}
              <button
                type="button"
                onClick={() => toggleSection(sectionKey)}
                aria-expanded={!isCollapsed}
                aria-controls={`content-${sectionKey}`}
                className="flex w-full cursor-pointer items-center justify-between gap-4 text-left"
              >
                {/* 左侧图标和标题 */}
                <div className="flex items-center gap-4">
                  <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-[#eaf0e7] text-[#42614a]">
                    <Icon size={22} />
                  </div>

                  <div>
                    <p className="text-xs font-medium text-[#8b9d89]">
                      SECTION {String(index + 1).padStart(2, "0")}
                    </p>

                    <h3 className="text-xl font-semibold text-[#254e3e]">
                      {section.title}
                    </h3>
                  </div>
                </div>

                {/* 右侧展开 / 折叠图标 */}
                <div className="no-print shrink-0 text-[#42614a]">
                  {isCollapsed ? <Plus size={22} /> : <Minus size={22} />}
                </div>
              </button>

              {/* Section 内容 */}
              <div
                id={`content-${sectionKey}`}
                className={`mt-6 ${isCollapsed ? "hidden print:block" : ""}`}
              >
                {section.id === "summary" && trip_summary ? (
                  <TripSummaryCard summary={trip_summary} />
                ) : (
                  <div className="markdown-content">
                    <ReactMarkdown
                      remarkPlugins={[remarkGfm]}
                      components={{
                        table: ({ children }) => (
                          <div className="table-scroll">
                            <table>{children}</table>
                          </div>
                        ),
                      }}
                    >
                      {section.content}
                    </ReactMarkdown>
                  </div>
                )}
              </div>
            </article>
          );
        })}
      </div>

      <p className="mt-6 text-xs leading-6 text-[#788578]">
        AI-generated travel plan. Please verify flight schedules, prices,
        opening hours, and booking availability before travelling.
      </p>
    </section>
  );
}
