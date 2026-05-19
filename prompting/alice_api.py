from prompting.model import Model, ModelMeta
import openai
import os
from dotenv import load_dotenv

load_dotenv()

YANDEX_CLOUD_FOLDER = "b1g3ntdh1a61rjr1prkq"
YANDEX_CLOUD_API_KEY = os.getenv("YANDEX_API_KEY")
YANDEX_CLOUD_MODEL = "aliceai-llm/latest"


class AliceApi(Model):

    def prompt(self, message: str) -> str | None:
        client = openai.OpenAI(
            api_key=YANDEX_CLOUD_API_KEY,
            base_url="https://rest-assistant.api.cloud.yandex.net/v1",
            project=YANDEX_CLOUD_FOLDER
        )

        response = client.responses.create(
            model=f"gpt://{YANDEX_CLOUD_FOLDER}/{YANDEX_CLOUD_MODEL}",
            input=message,
        )

        return response.output_text

    def get_meta(self) -> ModelMeta:
        return ModelMeta("alice_api", "api")
