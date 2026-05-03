import base64
import json
from fastapi import FastAPI, UploadFile, File
from openai import OpenAI

app = FastAPI()
client = OpenAI()

@app.post("/analyze-meal")
async def analyze_meal(file: UploadFile = File(...)):
    image_bytes = await file.read()
    b64 = base64.b64encode(image_bytes).decode("utf-8")

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": """
Analyze this food image quickly.
Return ONLY valid JSON:
{
  "food": "short food name",
  "calories": 620,
  "confidence": 0.82
}
"""
                    },
                    {
                        "type": "input_image",
                        "image_url": f"data:image/jpeg;base64,{b64}"
                    }
                ]
            }
        ]
    )

    text = response.output_text.strip()
    return json.loads(text)
