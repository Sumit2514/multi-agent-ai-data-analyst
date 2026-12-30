
import os
import json

from groq import Groq
from dotenv import load_dotenv
from pydantic import BaseModel, ValidationError

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing in .env")

client = Groq(api_key=api_key)


def ask_groq(
    system_prompt: str,
    user_prompt: str,
    output_schema: type[BaseModel]
):

    # Get the required Pydantic JSON schema
    schema = output_schema.model_json_schema()

    schema_text = json.dumps(schema, indent=2)

    json_instruction = f"""
    You MUST return a complete JSON object.

    Follow this JSON schema exactly:

    {schema_text}

    IMPORTANT:
    - Include every required field.
    - Do not omit any field.
    - Do not add unexpected fields.
    - Use the correct data types.
    - Do not return customer_id unless it is in the schema.
    - Do not return partial JSON.
    - Return only the JSON object.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt + "\n" + json_instruction
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        response_format={
            "type": "json_object"
        },
        temperature=0.1,
        max_tokens=1500
    )

    raw_response = response.choices[0].message.content

    if not raw_response:
        raise ValueError("Groq returned an empty response.")

    try:
        result = json.loads(raw_response)

        # Validate against the required Pydantic schema
        validated_result = output_schema.model_validate(result)

        return validated_result

    except (json.JSONDecodeError, ValidationError) as error:

        raise ValueError(
            f"Groq returned invalid structured output for "
            f"{output_schema.__name__}.\n"
            f"Validation error: {error}\n"
            f"Raw response: {raw_response}"
        ) from error
