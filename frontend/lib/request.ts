import axios from "axios";
import type { AxiosRequestConfig } from "axios";

const BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL ||
  "http://localhost:8000";

// 创建 Axios 实例
const request = axios.create({
  baseURL: BASE_URL,
  timeout: 120000,
  headers: {
    "Content-Type": "application/json",
  },
});

// 响应拦截器
request.interceptors.response.use(
  (response) => response,

  (error) => {
    const detail = error.response?.data?.detail;

    const message =
      typeof detail === "string"
        ? detail
        : error.message || "Request failed";

    return Promise.reject(new Error(message));
  }
);

// 封装 GET 请求
export async function get<T>(
  url: string,
  config?: AxiosRequestConfig
): Promise<T> {
  const response = await request.get<T>(url, config);
  return response.data;
}

// 封装 POST 请求
export async function post<T>(
  url: string,
  data?: unknown,
  config?: AxiosRequestConfig
): Promise<T> {
  const response = await request.post<T>(
    url,
    data,
    config
  );
  return response.data;
}

// 封装 PUT 请求
export async function put<T>(
  url: string,
  data?: unknown,
  config?: AxiosRequestConfig
): Promise<T> {
  const response = await request.put<T>(
    url,
    data,
    config
  );
  return response.data;
}

// 封装 DELETE 请求
export async function del<T>(
  url: string,
  config?: AxiosRequestConfig
): Promise<T> {
  const response = await request.delete<T>(url, config);
  return response.data;
}

export default request;