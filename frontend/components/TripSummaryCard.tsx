import type { TripSummary } from "@/types/travel";
import Image from "next/image";

interface TripSummaryCardProps {
  summary: TripSummary;
}

export default function TripSummaryCard({ summary }: TripSummaryCardProps) {
  const { departure, destination, duration, image } = summary;

  const items = [
    {
      label: "Departure",
      value: departure,
    },
    {
      label: "Destination",
      value: destination,
    },
    {
      label: "Duration",
      value: duration,
    },
  ];

  return (
    <div className="space-y-4">
      {/* 目的地封面图片 */}
      {image?.image_url && (
        <div>
          <div className="relative aspect-video max-h-[400px] w-full overflow-hidden rounded-xl">
            <Image
              src={image.image_url}
              alt={image.alt || destination}
              fill
              unoptimized
              crossOrigin="anonymous"
              className="object-cover object-center"
            />

            <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-black/10 to-transparent" />

            <h3 className="absolute bottom-5 left-6 text-3xl font-semibold text-white">
              {destination}
            </h3>
          </div>

          {/* 图片署名 */}
          <p className="mt-1 text-right text-xs text-[#859b86]">
            {image.photographer && (
              <>
                Photo by{" "}
                <a
                  href={image.photographer_url || image.source_url || undefined}
                  target="_blank"
                  rel="noreferrer"
                  className="hover:underline"
                >
                  {image.photographer}
                </a>{" "}
              </>
            )}

            <a
              href={image.source_url || undefined}
              target="_blank"
              rel="noreferrer"
              className="hover:underline"
            >
              {image.provider || "Image source"}
            </a>

            {image.license && (
              <>
                {" · "}
                <a
                  href={image.license_url || undefined}
                  target="_blank"
                  rel="noreferrer"
                >
                  {image.license}
                </a>
              </>
            )}
          </p>
        </div>
      )}

      {/* 旅行信息卡片 */}
      <div className="grid grid-cols-1 gap-2 sm:grid-cols-3">
        {items.map((item) => (
          <div key={item.label} className="rounded-lg bg-[#edf2e9] px-3 py-2">
            <p className="mb-1 text-xs text-[#788d76]">{item.label}</p>

            <p className="break-words text-sm font-medium text-[#254e3e]">
              {item.value}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}
