import logging
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from backend import run_travel_agent,TripSummaryResponse

logger = logging.getLogger(__name__) #创建日志记录器

#创建fastapi实例
app = FastAPI(
    title="TripMate AI",
    description="AI-powered travel planning assistant",
    version="1.0.0"
)

#配置CORS跨域
allowed_origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:3001",
    "http://127.0.0.1:3001",
]

frontend_url = os.getenv("FRONTEND_URL")

if frontend_url:
    allowed_origins.append(
        frontend_url.rstrip("/")
    )

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


#定义请求数据结构TravelRequest,自动请求参数校验
#Field用于进一步描述字段的限制条件
class TravelRequest(BaseModel):
    user_input: str = Field(
        min_length=1,
        max_length=3000
    )
    thread_id: str | None = None


#定义响应数据结构
class TravelResponse(BaseModel):
    thread_id: str
    answer: str
    trip_summary: TripSummaryResponse
    flight_results: str
    hotel_results: str
    itinerary: str
    llm_calls: int


#定义健康检查接口
#@app.get("/")是fastapi提供的路由装饰器，用于将health_check函数注册为HTTP GET请求的处理函数，并绑定到 / 路径
@app.get("/health")
def health_check():
    return {
        "status": "success",
        "message": "TripMate AI API is running"
    }


#定义生成旅游计划接口
@app.post(
    "/api/travel/plan",
    response_model=TravelResponse
)
def generate_travel_plan(request: TravelRequest):

    user_input = request.user_input.strip()

    if not user_input:
        #HTTPException创建一个HTTP异常对象，通过raise抛出错误
        raise HTTPException( 
            status_code=400,
            detail="Travel request cannot be empty."
        )

    try:
        result = run_travel_agent(
            user_input=user_input,
            thread_id=request.thread_id
        )

        return result

    except Exception:
        logger.exception("Travel plan generation failed")

        raise HTTPException(
            status_code=500,
            detail="Failed to generate travel plan."
        )