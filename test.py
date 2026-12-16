from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
# res=tavily_search("Best places to visit in Paris")
# print(res)
from backend import run_travel_agent
user_input=input("Enter your travel request:")

response= run_travel_agent(user_input,thread_id="test_user")
print(response["answer"])