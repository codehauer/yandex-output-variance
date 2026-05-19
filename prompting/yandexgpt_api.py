from prompting.model import Model, ModelMeta
import openai
import os
import requests
from dotenv import load_dotenv

load_dotenv()

YANDEX_CLOUD_FOLDER = "b1g3ntdh1a61rjr1prkq"
YANDEX_CLOUD_API_KEY = os.getenv("YANDEX_API_KEY")
YANDEX_CLOUD_MODEL = "yandexgpt-5-lite/latest"


class YandexGPTCloud(Model):

    def prompt(self, message: str) -> str | None:
        url = "https://ai.api.cloud.yandex.net/v1/responses"

        payload = {
            "model": "gpt://b1g3ntdh1a61rjr1prkq/yandexgpt-5-lite/latest",
            "input": message,
        }
        headers = {
            "Authorization": f"Api-Key {YANDEX_CLOUD_API_KEY}",
            "Content-Type": "application/json",
            "OpenAI-Project": "b1g3ntdh1a61rjr1prkq"
        }

        response = requests.request(
            "POST", url, json=payload, headers=headers).json()

        for content in response["output"][0]["content"]:
            if content["type"] == "output_text":
                return content["text"]

    def get_meta(self) -> ModelMeta:
        return ModelMeta("yandexgpt_api", "api")
