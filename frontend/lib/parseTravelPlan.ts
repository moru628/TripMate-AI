import type { TravelSection } from "@/types/travel";

const SECTIONS = [
  {
    id: "summary",
    title: "Trip Summary",
    keywords:
      /^(trip summary|travel summary|summary|overview|旅行概览|行程概览|旅行摘要)$/,
  },
  {
    id: "flights",
    title: "Flight Information",
    keywords:
      /^(flight information|flight details|flights|航班信息|机票信息|航班)$/,
  },
  {
    id: "hotels",
    title: "Hotel Suggestions",
    keywords:
      /^(hotel suggestions|hotel recommendations|accommodation|hotels|酒店推荐|住宿推荐)$/,
  },
  {
    id: "itinerary",
    title: "Day-by-Day Itinerary",
    keywords:
      /^(day-by-day itinerary|daily itinerary|itinerary|每日行程|行程安排)$/,
  },
  {
    id: "budget",
    title: "Estimated Budget",
    keywords:
      /^(estimated budget|travel budget|budget|预算|费用估算|旅行预算)$/,
  },
  {
    id: "recommendations",
    title: "Final Recommendations",
    keywords:
      /^(final recommendations|recommendations|travel tips|tips|旅行建议|最终建议|注意事项)$/,
  },
];

// 清洗章节标题
function normalizeTitle(title: string): string {
  return title
    // 移除数字 Emoji 中的特殊字符
    .replace(/[\uFE0F\u20E3]/g, "")

    // 移除 Emoji
    .replace(/\p{Extended_Pictographic}/gu, "")

    // 统一不同类型的连字符
    .replace(/[\u2010-\u2015]/g, "-")

    // 移除 Markdown 标题符号
    .replace(/^#{1,6}[ \t]+/, "")

    // 移除 Markdown 加粗符号
    .replace(/\*\*/g, "")

    // 移除数字编号
    .replace(/^[\s\d.、):：\-]+/, "")

    .trim();
}

// 根据标题识别章节类型
function identifySection(title: string) {
  const normalizedTitle = normalizeTitle(title)
    .replace(/\s*[\(（][^()（）]*[\)）]\s*$/, "")
    .trim()
    .toLowerCase();

  return SECTIONS.find((item) =>
    item.keywords.test(normalizedTitle)
  );
}

// 清除章节首尾的 Markdown 分隔线
function cleanContent(content: string): string {
  return content
    .trim()
    .replace(/^---[ \t]*\n?/, "")
    .replace(/\n?---[ \t]*$/, "")
    .trim();
}

export function parseTravelPlan(markdown: string): {
  title: string;
  sections: TravelSection[];
  preamble: string;
} {
  console.log("原始 Markdown：", markdown);

  // 统一换行符
  markdown = markdown.replace(/\r\n/g, "\n");

  // 提取一级标题
  const titleMatch = markdown.match(/^#[ \t]+(.+)$/m);

  const title =
    titleMatch?.[1]?.trim() || "Your travel plan";

  // 匹配所有二级、三级标题
  const headingRegex =
  /^(#{2,6}[ \t]+[^\n]+|\*\*[^\n]+?\*\*|\d+[.、)][ \t]+[^\n]+)[ \t]*$/gm;

  // 获取所有标题，再筛选出已知的六种章节
  const matches = Array.from(
    markdown.matchAll(headingRegex)
  ).filter((match) => identifySection(match[1]));
  // [
  //   {
  //     0: "## Trip Summary", 完整匹配到的标题
  //     1: "Trip Summary", 捕获到的章节名称
  //     index: 0 该标题在原始字符串中的起始位置
  //   },
  //   {
  //     0: "## Flight Information",
  //     1: "Flight Information",
  //     index: 28
  //   }
  // ]
  console.log("匹配结果：", matches);

  console.log(
    "成功识别的标题：",
    matches.map((match) => match[1])
  );

  // 如果模型没有按照预期的标题格式返回，
  // 保留完整内容，不丢失回答。
  if (matches.length === 0) {
    return {
      title,
      preamble: "",
      sections: [
        {
          id: "full-plan",
          title: "Travel Plan",
          content: markdown,
        },
      ],
    };
  }

  //截取每个章节的内容
  const sections: TravelSection[] = matches.map(
    (match, index) => {
      const start = match.index! + match[0].length;//从标题后的位置开始

      const end =
        matches[index + 1]?.index ??
        markdown.length;

      const sectionConfig = identifySection(match[1]);

      return {
        id: sectionConfig?.id || `section-${index}`,
        title: sectionConfig?.title || normalizeTitle(match[1]),
        content: cleanContent(
          markdown.slice(start, end)
        ),
      };
    }
  );

  // 提取第一个章节之前的内容
  const preamble = cleanContent(
    markdown
      .slice(0, matches[0].index)
      .replace(/^#[ \t]+.+$/m, "")
  );

  return {
    title,
    sections,
    preamble,
  };
}