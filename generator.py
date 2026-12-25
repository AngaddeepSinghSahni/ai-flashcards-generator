import logging

from google import genai
from google.genai import types
from dotenv import load_dotenv
from schema import StudySummary

# Load environment variables from the .env file
load_dotenv()

# Tried in order. These are small, fast models, which is enough for summarising notes.
MODELS = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]

# Wait up to 30 seconds for each model (the value is in milliseconds)
client = genai.Client(http_options=types.HttpOptions(timeout=30_000))


def generate_study_materials(text_input: str) -> StudySummary:
    prompt = f"Analyze the following study material, summarize key concepts, and create active-recall flashcards:\n\n{text_input}"

    last_error = None
    for model in MODELS:
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=StudySummary,
                    thinking_config=types.ThinkingConfig(thinking_level="low"),
                ),
            )
        except Exception as e:
            # Usually the model is busy, too slow or over its free limit, so try the next one
            logging.warning("%s failed: %s", model, e)
            last_error = e
            continue

        # parsed is None if the model's reply didn't match the schema
        if response.parsed is not None:
            return response.parsed
        last_error = ValueError(f"{model} returned an unexpected reply.")

    raise last_error
