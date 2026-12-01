import os
import certifi
from dotenv import load_dotenv
from pydantic import BaseModel, Field, ConfigDict, field_validator
from tools.image_tool import search_destination_image
import logging

logger = logging.getLogger(__name__)

load_dotenv()

os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

from typing import TypedDict, Annotated, Any
import operator
import uuid

import psycopg
from psycopg.rows import dict_row

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.postgres import PostgresSaver
from langchain_core.messages import (
    AnyMessage,
    HumanMessage,
    AIMessage,
    SystemMessage,
)
from langchain_groq import ChatGroq
from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights

def get_database_url():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError(
            "DATABASE_URL is missing. Please add your Render PostgreSQL External Database URL to .env"
        )

    #判断是否需要添加SSL参数
    if "sslmode=" not in database_url:
        separator = "&" if "?" in database_url else "?"
        database_url = f"{database_url}{separator}sslmode=require"

    return database_url


GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing. Please add it to your .env file.")

# LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=GROQ_API_KEY
)

#state
class TripSummary(BaseModel):
    model_config = ConfigDict(extra="forbid")

    departure: str = Field(
        description="Departure city with conventional capitalization"
    )

    destination: str = Field(
        description="Destination city with conventional capitalization"
    )

    duration: str = Field(
        description="Travel duration, such as 7 days"
    )

    @field_validator("departure", "destination")
    @classmethod
    def normalize_location(cls, value: str) -> str:
        value = " ".join(value.split())

        if value.lower() == "not specified" or not value:
            return "Not specified"

        if value.islower():
            return value.title()

        return value

# 图片 API 返回的信息
class DestinationImage(BaseModel):
    image_url: str
    photographer: str | None = None
    photographer_url: str | None = None
    source_url: str | None = None
    alt: str | None = None
    provider: str | None = None
    license: str | None = None
    license_url: str | None = None
    download_location: str | None = None


class TripSummaryResponse(TripSummary):
    image: DestinationImage | None = None

#Summary 结构化输出模型
summary_llm = llm.with_structured_output(
    TripSummary,
    method="json_schema",
    strict=True
)

#state
class TravelState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    user_query:str
    trip_summary: dict[str, Any] | None
    flight_results: str
    hotel_results: str
    itinerary: str
    llm_calls: int


# summary agent
def summary_agent(state: TravelState):
    prompt = f"""
    Extract essential travel information from
    the user's travel request.

    User Request:
    {state['user_query']}

    Extract the following fields:

    - departure: departure city
    - destination: destination city
    - duration: travel duration, such as "7 days"

    Requirements:
    - Keep each value concise.
    - Do not invent missing information.
    - If a field is unknown, use "Not specified".
    - Use the user's language for field values.
    """

    response = summary_llm.invoke([
        SystemMessage(
            content="You are a travel information extraction assistant."
        ),
        HumanMessage(content=prompt)
    ])

    image = None

    if (
        response.destination.strip()
        and response.destination.strip().lower() != "not specified"
    ):
        try:
            image = search_destination_image(
                response.destination
            )

        except Exception:
            logger.exception(
                "Failed to fetch destination image."
            )

    #合并旅行信息与图片信息
    trip_summary = TripSummaryResponse(
        **response.model_dump(),
        image=image
    )

    return {
        "trip_summary": trip_summary.model_dump(),
        "llm_calls": state.get("llm_calls", 0) + 1
    }


#flight agent
def flight_agent(state: TravelState):
    query = state["user_query"]
    flight_data = search_flights(query)

    return {
        "flight_results": flight_data,
        "messages": [
            AIMessage(content="Flight results fetched.")
        ],
        "llm_calls": state.get("llm_calls", 0) + 1
    }

#hotel agent
def hotel_agent(state: TravelState):
    query = f"Best hotels for {state['user_query']}"
    hotel_results = tavily_search(query)

    return {
        "hotel_results": hotel_results,
        "messages": [
            AIMessage(content="Hotel information fetched.")
        ],
        "llm_calls": state.get("llm_calls", 0) + 1
    }

#itinerary agent
def itinerary_agent(state: TravelState):
    prompt = f"""
      Create a complete travel itinerary.

      User Query:
        {state['user_query']}

      Trip Summary:
        {state['trip_summary']}

      Flight Results:
        {state['flight_results']}

      Hotel Results:
        {state['hotel_results']}

      Make the itinerary practical, budget-aware, and easy to follow.
    """

    response = llm.invoke([
        SystemMessage(content="You are an expert travel planner."),
        HumanMessage(content=prompt)
    ])

    return {
        "itinerary": response.content,
        "messages": [response],
        "llm_calls": state.get("llm_calls", 0) + 1
    }

#final agent
def final_agent(state: TravelState):
    summary = state["trip_summary"] or {}

    final_prompt = f"""
      Generate the final travel response for the user.

      User Request:
        {state['user_query']}

      Trip Summary:
        Departure: {summary.get('departure')}
        Destination: {summary.get('destination')}
        Duration: {summary.get('duration')}

      Flights:
        {state['flight_results']}

      Hotels:
        {state['hotel_results']}

      Itinerary:
        {state['itinerary']}

    MANDATORY OUTPUT FORMAT:

    Start with exactly one Markdown H1 title.

    Then generate exactly six sections using
    the following Markdown H2 headings:

    ## Trip Summary
    ## Flight Information
    ## Hotel Suggestions
    ## Day-by-Day Itinerary
    ## Estimated Budget
    ## Final Recommendations

    Formatting Rules:
    - Use the six headings exactly as written.
    - Every section heading must start with "## ".
    - Do not replace headings with bold text.
    - Do not add numbers before section headings.
    - Do not add emojis to section headings.
    - Do not translate the section headings.
    - Do not rename or omit any section.
    - Write section content in the user's language.
    - Do not wrap the entire response in a code block.
    - Use Markdown tables and lists when appropriate.

    Data Accuracy Rules:
    - Use the provided trip summary as the source of truth.
    - Do not invent unavailable flight information.
    - Do not invent hotel prices or availability.
    - Do not assume travel dates if not provided.
    - If information is unavailable, state that clearly.
    - Clearly distinguish estimated costs from verified prices.
    - Mention that the flight API may not provide ticket prices.

    Keep the response practical and useful.
    """

    response = llm.invoke([
        SystemMessage(content="You are a professional AI travel booking assistant."),
        HumanMessage(content=final_prompt)
    ])

    return {
        "messages": [response],
        "llm_calls": state.get("llm_calls", 0) + 1
    }

#build graph
graph = StateGraph(TravelState)

graph.add_node("summary_agent", summary_agent)
graph.add_node("flight_agent", flight_agent)
graph.add_node("hotel_agent", hotel_agent)
graph.add_node("itinerary_agent", itinerary_agent)
graph.add_node("final_agent", final_agent)

graph.add_edge(START, "summary_agent")
graph.add_edge("summary_agent", "flight_agent")
graph.add_edge("flight_agent", "hotel_agent")
graph.add_edge("hotel_agent", "itinerary_agent")
graph.add_edge("itinerary_agent", "final_agent")
graph.add_edge("final_agent", END)

#postgreSQL checkpointer
DATABASE_URL = get_database_url()

_conn = psycopg.connect(
    DATABASE_URL,
    autocommit=True,
    row_factory=dict_row
)

checkpointer = PostgresSaver(_conn)
checkpointer.setup()

travel_graph = graph.compile(checkpointer=checkpointer)

#function for fastAPI
def run_travel_agent(user_input: str, thread_id: str | None = None):
    if not thread_id:
        thread_id = f"user_{uuid.uuid4().hex}"

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    result = travel_graph.invoke(
        {
            "messages": [
                HumanMessage(content=user_input)
            ],
            "user_query": user_input,
            "trip_summary": None,
            "flight_results": "",
            "hotel_results": "",
            "itinerary": "",
            "llm_calls": 0
        },
        config=config
    )

    final_answer = result["messages"][-1].content

    return {
        "thread_id": thread_id,
        "answer": final_answer,
        "trip_summary": result["trip_summary"],
        "flight_results": result.get("flight_results", ""),
        "hotel_results": result.get("hotel_results", ""),
        "itinerary": result.get("itinerary", ""),
        "llm_calls": result.get("llm_calls", 0),
    }