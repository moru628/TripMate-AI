from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

#创建tavily实例
client = TavilyClient(
  api_key = os.getenv("TAVILY_API_KEY")
)

#文本截断函数
def truncate_snippet(text: str, max_length: int = 300) -> str:

    if len(text) <= max_length:
        return text

    truncated = text[:max_length]

    #查找最后一个中英文句子结束符
    last_index = max(
        truncated.rfind("。"),#rfind()从右向左查找指定字符串，并返回其索引位置
        truncated.rfind("！"),
        truncated.rfind("？"),
        truncated.rfind("；"),
        truncated.rfind(". "),
        truncated.rfind("!"),
        truncated.rfind("?")
    )

    # 避免标点位置过于靠前，导致丢失大量信息
    if last_index >= max_length * 0.7:
        return truncated[:last_index + 1]

    return truncated + "..."

def tavily_search(query):
  #调用tavily api
  response = client.search(
    query = query,
    max_results = 5
  )
# response返回数据格式
#   {
#     "query": "东京值得推荐的旅游景点",
#     "results": [
#         {
#             "title": "东京旅游攻略",
#             "url": "https://example.com/tokyo",
#             "content": "东京拥有许多著名的旅游景点...",
#             "score": 0.95
#         },
#         {
#             "title": "东京必去景点推荐",
#             "url": "https://example.com/travel",
#             "content": "浅草寺是东京著名的历史景点...",
#             "score": 0.89
#         }
#     ]
# }

  results = []

#enumerate同时获取元素索引和元素本身
  for i,r in enumerate(response["results"], 1):
    title = r.get("title", "Unknown") #当title不存在时，返回默认值unknown
    url = r.get("url","")
    snippet = r.get("content","").strip()

    if len(snippet) > 300:
      snippet = snippet[:300].rsplit(" ", 1)[0] + "..."

    # snippet = truncate_snippet(snippet, 300)

    results.append(f"{i}, **{title}**\n {snippet}")

  return "\n\n".join(results)
  #\n\n每条搜索结果之间会空一行