
import os
import base64
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv(
    "NEBIUS_MODEL",
    "nvidia/Nemotron-3.5-Super-VL"
)

def get_api_key():
    key = os.getenv("NEBIUS_API_KEY")

    if not key:
        try:
            import streamlit as st
            key = st.secrets.get("NEBIUS_API_KEY")
        except Exception:
            key = None

    return key


def analyze_equipment(
    equipment,
    issue,
    description,
    image=None
):
    api_key = get_api_key()

    if not api_key:
        raise ValueError(
            "Nebius API key is missing. "
            "Configure NEBIUS_API_KEY in your environment."
        )

    client = OpenAI(
        base_url="https://api.tokenfactory.nebius.com/v1/",
        api_key=api_key
    )

    prompt = f"""
You are LabSentry AI, a laboratory equipment
troubleshooting assistant.

Analyze the reported equipment issue.

Equipment: {equipment}
Reported issue: {issue}
User description: {description}

Provide a structured technical assessment with:

1. Problem summary
2. Possible causes (ranked by likelihood)
3. Recommended initial checks
4. Safe troubleshooting steps
5. Maintenance priority (Low, Medium, High, Critical)
6. When to stop using the equipment
7. When to contact a qualified technician
8. Preventive maintenance suggestions

Important rules:
- Do not claim certainty without evidence.
- Distinguish observations from possible causes.
- Never recommend bypassing safety interlocks.
- Do not recommend opening high-voltage,
  pressurized, hot or hazardous equipment.
- If the image is unclear, say so.
- Never invent sensor readings or test results.
- This is an informational assistant, not a
  replacement for a qualified technician.
"""

    user_content = [{"type": "text", "text": prompt}]

    if image is not None:
        image_bytes = image.getvalue()
        encoded = base64.b64encode(image_bytes).decode("utf-8")
        mime = image.type or "image/jpeg"

        user_content.append({
            "type": "image_url",
            "image_url": {
                "url": f"data:{mime};base64,{encoded}"
            }
        })

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a careful laboratory "
                    "equipment troubleshooting assistant."
                )
            },
            {
                "role": "user",
                "content": user_content
            }
        ],
        temperature=0.2,
        max_tokens=1800
    )

    return response.choices[0].message.content
