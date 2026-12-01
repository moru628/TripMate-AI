export interface TravelRequest {
  user_input: string;
  thread_id?: string | null;
}

export interface TravelResponse {
  thread_id: string;
  answer: string;
  trip_summary: TripSummary;
  flight_results: string;
  hotel_results: string;
  itinerary: string;
  llm_calls: number;
}

export interface TravelSection {
  id: string;
  title: string;
  content: string;
}

export interface TripSummary {
  departure: string;
  destination: string;
  duration: string;
  image: DestinationImage | null;
}

export interface DestinationImage {
  image_url: string;
  photographer?: string | null;
  photographer_url?: string | null;
  source_url?: string | null;
  alt?: string | null;
  provider?: string | null;
  license?: string | null;
  license_url?: string | null;
  download_location?: string | null;
}