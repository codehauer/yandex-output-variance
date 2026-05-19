from prompting.model import Model
from typing import List
from datetime import datetime
import pytz
from retry import retry
import pandas as pd
from threading import Thread
from pandas import DataFrame
import os
from tqdm import tqdm

tz = pytz.timezone("Europe/Berlin")


class ModelRunner(Thread):

    def __init__(self, model: Model, prompts: List[tuple[str, str]], out_file: str) -> None:
        """
        Docstring for __init__

        :param model: Description
        :type model: Model
        :param prompts: first element is id second element is prompt
        :type prompts: List[tuple[str, str]] 
        :param outdir: Description
        :type outdir: str
        """
        Thread.__init__(self)
        self.model = model
        self.out_file = out_file
        self.prompts = prompts

        if not os.path.exists(self.out_file):
            df = pd.DataFrame({"prompt_id": [], "output": [], "start_time": [
            ], "end_time": []})
            df.to_csv(self.out_file, index=False)

        self.outputs: DataFrame = pd.read_csv(self.out_file)

    @retry(tries=3, delay=10, backoff=2)
    def prompt_internal(self, message: str) -> str:
        result = self.model.prompt(message)
        if not result:
            raise Exception()
        return result

    def run(self):
        for prompt_id, prompt_text in tqdm(self.prompts):

            if prompt_id in self.outputs["prompt_id"].values:
                continue

            start_time = datetime.now(tz)
            output = None
            try:
                output = self.prompt_internal(prompt_text)
            except Exception as ex:
                print("[ERROR] failed to prompt llm...")
                print(ex)
            end_time = datetime.now(tz)

            if not output:
                print(f"Unable to retrieve output for prompt {prompt_id}")
                continue

            self.outputs.loc[len(self.outputs)] = [
                prompt_id, output, start_time, end_time]
            self.outputs.to_csv(self.out_file, index=False)
