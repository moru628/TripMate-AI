from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
# res = tavily_search("best hotels in india")
# print(res)

# res = search_flights("Plan a 1 days China trip from Japan")
res = search_flights("Plan a 1 days trip from Japan to China")
print(res)