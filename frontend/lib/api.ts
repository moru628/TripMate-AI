import { post } from "@/lib/request";

import type {
  TravelRequest,
  TravelResponse,
} from "@/types/travel";

export function generateTravelPlan(
  data: TravelRequest
): Promise<TravelResponse> {
  return post<TravelResponse>(
    "/api/travel/plan",
    data
  );
}