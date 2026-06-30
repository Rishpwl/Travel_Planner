import os
import json
from django.core.cache import cache


import google.generativeai as genai

from dotenv import load_dotenv
from .prompts import itinerary_prompt

load_dotenv()

genai.configure(

    api_key=os.getenv("GEMINI_API_KEY")

)

model = genai.GenerativeModel(

    "gemini-2.5-flash"

)

def create_cache_key(trip):
    return (
        f"trip:"
        f"{trip.destination}:"
        f"{trip.number_of_days}:"
        f"{trip.budget}:"
        f"{trip.travel_type}:"
        f"{trip.interests}"
    )


def generate_itinerary(trip):

    # Step 1: Generate unique cache key
    cache_key = create_cache_key(trip)

    # Step 2: Check Redis first
    cached_data = cache.get(cache_key)

    if cached_data:
        print("✅ Redis Cache Hit")
        return cached_data

    print("❌ Cache Miss")
    print("Calling Gemini API...")

    # Step 3: Generate prompt
    prompt = itinerary_prompt(trip)

    # Step 4: Call Gemini
    response = model.generate_content(prompt)

    # Step 5: Clean response
    text = response.text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "").replace("```", "").strip()

    # Step 6: Convert JSON string to Python dictionary
    result = json.loads(text)

    # Step 7: Save in Redis for 1 hour
    cache.set(
        cache_key,
        result,
        timeout=3600
    )

    return result