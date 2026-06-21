import os
import base64
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

VISION_MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"

# ---- MODE B: Improve an existing furnished room ----
IMPROVE_PROMPT = """You are an expert interior designer analyzing a room photo.

Look at this room carefully and respond with ONLY valid JSON (no markdown, no explanation, no code fences) in exactly this structure:

{
  "mode": "improve",
  "detected_style": "the current design style (e.g. Modern Minimalist, Bohemian, Traditional, Industrial)",
  "room_type": "what type of room this is (e.g. Living Room, Bedroom)",
  "existing_furniture": ["list", "of", "furniture", "items", "you", "see"],
  "color_palette": ["#hexcode1", "#hexcode2", "#hexcode3", "#hexcode4"],
  "layout_issues": ["specific issue 1", "specific issue 2"],
  "recommendations": [
    {
      "item": "specific product name/type (e.g. 'Mid-century walnut TV console')",
      "category": "furniture category (e.g. Storage, Seating, Lighting, Decor, Table)",
      "reason": "why this would improve the room",
      "estimated_price_range": "e.g. $150-300"
    }
  ],
  "layout_summary": "2-3 sentences describing where the new/replacement pieces should go in the room",
  "overall_assessment": "2-3 sentence summary of the room's current state and potential"
}

Provide exactly 5 recommendations. Be specific and realistic about furniture names so they could be searched for online. Base the color palette on colors actually visible in the photo. For "category" use ONLY one of these exact words: Seating, Lighting, Storage, Table, Decor, Rug."""


# ---- MODE A: Furnish an empty room from scratch ----
FURNISH_PROMPT = """You are an expert interior designer planning a complete room from an empty or mostly-empty space.

Look at this room carefully — note its dimensions (estimate), windows, doors, wall color, flooring, and natural light. Then respond with ONLY valid JSON (no markdown, no explanation, no code fences) in exactly this structure:

{
  "mode": "furnish",
  "room_type": "what type of room this is (e.g. Living Room, Bedroom)",
  "recommended_style": "the design style you recommend for this space and why it suits the room",
  "suggested_wall_color": "a specific paint color name and approximate hex code (e.g. 'Sherwin Williams Agreeable Gray, #D1CBC1')",
  "color_palette": ["#hexcode1", "#hexcode2", "#hexcode3", "#hexcode4"],
  "shopping_list": [
    {
      "item": "specific product name/type",
      "category": "furniture category",
      "reason": "where it goes and why",
      "estimated_price_range": "e.g. $150-300"
    }
  ],
  "layout_summary": "3-4 sentences describing the complete furniture placement plan for this room",
  "lighting_plan": "1-2 sentences on lighting fixtures and placement",
  "wall_decor": "1-2 sentences on art/decor suggestions and placement",
  "overall_plan": "2-3 sentence summary describing the complete vision for this room"
}

Provide 6-8 items in shopping_list combining furniture, lighting, and decor. For "category" use ONLY one of these exact words: Seating, Lighting, Storage, Table, Decor, Rug. Be specific and realistic about product names so they could be searched for online."""


def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def analyze_room(image_path, mode="improve"):
    """Send room photo to Groq vision model. mode = 'improve' or 'furnish'."""

    base64_image = encode_image(image_path)
    prompt = FURNISH_PROMPT if mode == "furnish" else IMPROVE_PROMPT

    print(f"🔍 Analyzing room with AI vision (mode: {mode})...")

    response = client.chat.completions.create(
        model=VISION_MODEL,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ],
        temperature=0.5,
        max_tokens=2000
    )

    raw_content = response.choices[0].message.content

    cleaned = raw_content.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("```")[1]
        if cleaned.startswith("json"):
            cleaned = cleaned[4:]

    try:
        result = json.loads(cleaned)
        return result
    except json.JSONDecodeError as e:
        print(f"❌ Failed to parse JSON: {e}")
        print(f"Raw response: {raw_content}")
        return None


if __name__ == "__main__":
    test_path = "data/test_room.jpg"
    if os.path.exists(test_path):
        result = analyze_room(test_path, mode="improve")
        if result:
            print(json.dumps(result, indent=2))
    else:
        print(f"⚠️ No test image found at {test_path}.")