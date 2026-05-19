from openai import OpenAI
from prompting.model import ModelMeta, Model
import os


class Mistral(Model):

    def __init__(self) -> None:
        api_key = os.getenv("SCW_SECRET_KEY")
        self.client = OpenAI(
            base_url="https://api.scaleway.ai/65e630e7-19e0-4ab9-95c4-23a94431ce87/v1",
            api_key=api_key
        )

    def prompt(self, message: str) -> str | None:
        response = self.client.chat.completions.create(
            model="mistral-small-3.2-24b-instruct-2506",
            messages=[
                {"role": "user", "content": message},
            ],
        )
        return response.choices[0].message.content

    def get_meta(self) -> ModelMeta:
        return ModelMeta(access_type="local", id="mistral-small-24b-3.2")
