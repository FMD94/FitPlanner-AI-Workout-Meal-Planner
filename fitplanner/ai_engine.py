import os
from openai import OpenAI
from .schemas import Profile, Plan
from .prompts import build_prompt

def generate_plan(profile: Profile, client=None) -> Plan:
    if client is None:
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            raise RuntimeError("API configuration missing.")
        client = OpenAI(api_key=key, timeout=60.0, max_retries=1)
    response = client.responses.parse(
        model="gpt-4.1-mini",
        input=build_prompt(profile),
        text_format=Plan,
        max_output_tokens=6000,
    )
    if response.status != "completed" or response.output_parsed is None:
        raise ValueError("Incomplete or refused model response.")
    return response.output_parsed.check_plan(profile.training_days)
