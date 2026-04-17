export type UrgencyLevel = "Low" | "Medium" | "High" | "Critical";
export type Category = "Food" | "Medical" | "Shelter" | "Other";

export type Report = {
  id: string;
  extracted_text: string;
  category: Category;
  urgency_level: UrgencyLevel;
  latitude: number;
  longitude: number;
  created_at: string;
};
