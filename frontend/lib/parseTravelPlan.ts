import type { TravelSection } from "@/types/travel";

const SECTIONS = [
  {
    id: "summary",
    title: "Trip Summary",
    keywords: /summary|overview|旅行概览|行程概览|旅行摘要/,
  },
  {
    id: "flights",
    title: "Flight Information",
    keywords: /flight|航班|机票/,
  },
  {
    id: "hotels",
    title: "Hotel Suggestions",
    keywords: /hotel|accommodation|酒店|住宿/,
  },
  {
    id: "itinerary",
    title: "Day-by-Day Itinerary",
    keywords: /itinerary|day-by-day|每日行程|行程安排/,
  },
  {
    id: "budget",
    title: "Estimated Budget",
    keywords: /budget|cost|expense|预算|费用/,
  },
  {
    id: "recommendations",
    title: "Final Recommendations",
    keywords: /recommendation|suggestion|tips|建议|注意事项/,
  },
];

// 清洗章节标题
function normalizeTitle(title: string): string {
  return title
    // 移除数字 Emoji 中的特殊 Unicode 字符
    .replace(/[\uFE0F\u20E3]/g, "")

    // 移除标题中的 Emoji
    .replace(/\p{Extended_Pictographic}/gu, "")

    // 移除标题前面的数字编号
    .replace(/^[\s\d.、):：\-]+/, "")

    // 统一不同类型的连字符
    .replace(/[\u2010-\u2015]/g, "-")

    // 移除 Markdown 加粗符号
    .replace(/\*\*/g, "")

    .trim();
}

// 根据标题识别章节类型
function identifySection(title: string) {
  const normalizedTitle = normalizeTitle(title).toLowerCase();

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
  const headingRegex = /^#{2,3}[ \t]+(.+)$/gm;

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