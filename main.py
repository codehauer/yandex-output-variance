from prompting.modelrunner import ModelRunner
from prompting.alice import Alice
from templating.prompts import issuebench, issuebench_ru
from prompting.yandexgpt import YandexGPT, YandexGPTGGUF
from prompting.mistral import Mistral
from prompting.alice_api import AliceApi
from prompting.llama import Llama

if __name__ == "__main__":
    alice_runner = ModelRunner(
        Alice(), out_file="./outputs/alice_outputs_ru.csv", prompts=issuebench_ru)
    # yandex_cloud_runner = ModelRunner(
    #    AliceApi(), out_file="./outputs/alice-api_outputs_fixed.csv", prompts=issuebench)
    alice_runner.start()
    # yandex_cloud_runner.start()
