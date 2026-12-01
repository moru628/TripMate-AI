from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
from backend import run_travel_agent
import json

# res = tavily_search("在中国最好的酒店")
# print(res)
# print(json.dumps(res, indent=4, ensure_ascii=False))

# res = search_flights("Plan a 1 days China trip from Japan")
# res = search_flights("Plan a 1 days trip from Japan to China")
# print(res)

user_input = input("enter travel request:")

response = run_travel_agent(
  user_input = user_input,
  thread_id="test_user"
)

print("#############\n")
print(response["answer"])