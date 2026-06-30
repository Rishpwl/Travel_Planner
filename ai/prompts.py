def itinerary_prompt(trip):

    return f"""
You are an expert travel planner.

Generate a {trip.number_of_days}-day itinerary.

Destination:
{trip.destination}

Budget:
₹{trip.budget}

Travel Type:
{trip.travel_type}

Interests:
{trip.interests}

Return ONLY valid JSON.

Format:

{{
    "destination":"",
    "days":[
        {{
            "day":1,
            "morning":"",
            "afternoon":"",
            "evening":"",
            "estimated_cost":"",
            "travel_tip":""
        }}
    ]
}}

Do not return markdown.

Do not return explanation.

Return JSON only.
"""