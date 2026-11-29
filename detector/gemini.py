"""One call to Gemini on Vertex AI: a prompt, optionally a picture, a JSON reply. Needs GOOGLE_CLOUD_PROJECT and
GOOGLE_CLOUD_LOCATION in the environment (see .env.example)."""

import asyncio
import os
import random


class Gemini:
    def __init__(self, model: str, thinking: str | None, retries: int = 7) -> None:
        from google import genai  # imported here so scoring stored answers needs no Google package

        self.model, self.thinking, self.retries = model, thinking, retries
        self.client = genai.Client(vertexai=True, project=os.environ["GOOGLE_CLOUD_PROJECT"],
                                   location=os.environ["GOOGLE_CLOUD_LOCATION"])

    def _config(self, resolution: str | None):
        from google.genai import types

        return types.GenerateContentConfig(
            temperature=0, response_mime_type="application/json",
            # LOW bills the picture as fewer tokens; colour reads the same at LOW (README, "Cost")
            media_resolution=getattr(types.MediaResolution, f"MEDIA_RESOLUTION_{resolution}") if resolution else None,
            thinking_config=types.ThinkingConfig(thinking_level=self.thinking) if self.thinking else None)

    async def call(self, prompt: str, image: bytes | None = None, mime: str | None = None,
                   resolution: str | None = None) -> dict:
        """{"raw", "input_tokens", "output_tokens", "thinking_tokens"}. Retries rate limits and server errors."""
        from google.genai import errors, types

        contents = [prompt] if image is None else [types.Part.from_bytes(data=image, mime_type=mime), prompt]
        for attempt in range(self.retries + 1):
            try:
                resp = await self.client.aio.models.generate_content(
                    model=self.model, contents=contents, config=self._config(resolution))
                usage = resp.usage_metadata
                return {"raw": resp.text, "input_tokens": usage.prompt_token_count or 0,
                        "output_tokens": usage.candidates_token_count or 0,
                        "thinking_tokens": usage.thoughts_token_count or 0}
            except errors.APIError as e:  # a rate limit or a server error passes; a bad request or bad credentials do not
                if attempt == self.retries or e.code not in (429, 500, 502, 503, 504):
                    raise
                await asyncio.sleep(min(2 ** attempt, 30) + random.random())  # spread out, so parallel calls do not retry together
