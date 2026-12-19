
import json

from openai import OpenAI
from pydantic import ValidationError

from app.prompts.templates import SYSTEM_PROMPT, create_user_prompt
from app.schema.device import Device
from app.config import API_KEY, MODEL_NAME, BASE_URL


client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)


# Basic Prompt Injection Detection
SUSPICIOUS_PHRASES = [
    "ignore previous",
    "system prompt",
    "you are now",
]


def check_prompt_injection(text: str) -> None:
    normalized_text = text.lower()

    for phrase in SUSPICIOUS_PHRASES:
        if phrase in normalized_text:
            raise ValueError("Suspicious input detected.")


def extract_device(text: str) -> Device:

    check_prompt_injection(text)

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": create_user_prompt(
                text,
                Device.model_json_schema()
            )
        }
    ]

    # 3. Maximum 2 retries (3 attempts total)
    max_retries = 2

    for attempt in range(max_retries + 1):

        try:
            # 4. Call the LLM
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=messages,
                response_format={"type": "json_object"}
            )

            # 5. Extract JSON content
            response_content = response.choices[0].message.content

            if not response_content:
                raise ValueError("The LLM returned an empty response.")

            # 6. Parse JSON
            device_data = json.loads(response_content)

            # 7. Validate using Pydantic
            device = Device.model_validate(device_data)

            return device

        except (ValidationError, json.JSONDecodeError) as error:

            if attempt == max_retries:
                raise ValueError(
                    "Failed to extract valid device information "
                    "after maximum retries."
                ) from error

            # 8. Send validation error back to the LLM
            messages.append({
                "role": "assistant",
                "content": response_content
            })

            messages.append({
                "role": "user",
                "content": (
                    "Your previous response was invalid.\n"
                    f"Error details: {error}\n"
                    "Correct the JSON and return valid JSON only."
                )
            })
