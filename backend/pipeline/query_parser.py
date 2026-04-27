
import os
import json
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

PARSE_SYSTEM = """You parse user queries about local business reviews.
Return ONLY valid JSON — no markdown, no explanation.

Modes:
  single   — one business asked about
  compare  — two businesses being compared
  city     — city-wide search (no specific business named)
  followup — follow-up question about previous result

JSON format:
{
  "mode": "<single|compare|city|followup>",
  "businesses": ["<Business Name>"],   // list, empty for city/followup
  "city": "<city name or empty string>"
}

Examples:
"How is K Soul Chicken in San Francisco?"  -> {"mode":"single","businesses":["K Soul Chicken"],"city":"San Francisco"}
"chicken king dallas"                      -> {"mode":"single","businesses":["Chicken King"],"city":"Dallas"}
"rowdy rooster in new york"                -> {"mode":"single","businesses":["Rowdy Rooster"],"city":"New York"}
"K Soul vs Rowdy Rooster"                  -> {"mode":"compare","businesses":["K Soul Chicken","Rowdy Rooster"],"city":""}
"compare Minnie Bell and Chicken King"     -> {"mode":"compare","businesses":["Minnie Bell","Chicken King"],"city":""}
"Best chicken in New York"                 -> {"mode":"city","businesses":[],"city":"New York"}
"top restaurants in San Francisco"         -> {"mode":"city","businesses":[],"city":"San Francisco"}
"what about the sauce?"                    -> {"mode":"followup","businesses":[],"city":""}
"tell me more"                             -> {"mode":"followup","businesses":[],"city":""}
"chiken king"                              -> {"mode":"single","businesses":["Chicken King"],"city":""}
"K Sool Chicken SF"                        -> {"mode":"single","businesses":["K Soul Chicken"],"city":"San Francisco"}
"""

def parse_query(query: str) -> dict:
    
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": PARSE_SYSTEM},
                {"role": "user",   "content": query}
            ],
            max_tokens=200,
            temperature=0.1,   # low temp = deterministic structured output
        )
        raw = response.choices[0].message.content.strip()

        raw = re.sub(r"```json|```", "", raw).strip()
        return json.loads(raw)

    except (json.JSONDecodeError, Exception):
        return {
            "mode":       "single",
            "businesses": [query.strip()],
            "city":       ""
        }
