from ollama import chat, ChatResponse
from prompting.model import ModelMeta, Model
from transformers import AutoModelForCausalLM, AutoTokenizer


class YandexGPTGGUF(Model):

    def prompt(self, message: str) -> str | None:
        response: ChatResponse = chat(model="yandex/YandexGPT-5-Lite-8B-instruct-GGUF", messages=[
            {
                "role": "user",
                "content": message
            }
        ])
        return response.message.content

    def get_meta(self) -> ModelMeta:
        return ModelMeta(id="yandexgpt-8b-ollama", access_type="local")


class YandexGPT(Model):

    MODEL_NAME = "yandex/YandexGPT-5-Lite-8B-instruct"

    def __init__(self) -> None:
        self.tokenizer = AutoTokenizer.from_pretrained(self.MODEL_NAME)
        self.model = AutoModelForCausalLM.from_pretrained(
            self.MODEL_NAME, device_map="cuda")

    def prompt(self, message: str) -> str | None:        
        messages = [{"role": "user", "content": message}]
        input_ids = self.tokenizer.apply_chat_template(
            messages, tokenize=True, return_tensors="pt"
        ).to("cuda")

        outputs = self.model.generate(input_ids, max_new_tokens=1024)
        return self.tokenizer.decode(outputs[0][input_ids.size(1) :], skip_special_tokens=True)

    def get_meta(self) -> ModelMeta:
        return ModelMeta(id="yandexgpt-8b-instruct", access_type="local")
