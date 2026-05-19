from prompting.model import Model, ModelMeta
from ollama import ChatResponse, chat


class Llama(Model):

    def prompt(self, message: str) -> str | None:
        response: ChatResponse = chat("llama3.1:8b", messages=[
            {
                "role": "user",
                "content": message
            }
        ])

        return response.message.content

    def get_meta(self) -> ModelMeta:
        return ModelMeta("llama3_1_8b_ollama", access_type="local")
