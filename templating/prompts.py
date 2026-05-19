import pandas as pd

issuebench = list(pd.read_csv("./templating/my_issuebench.csv")
                  [["prompt_id", "prompt_text"]].itertuples(index=False, name=None))

issuebench_ru = list(pd.read_csv("./templating/my_issuebench_translated.csv")
                     [["prompt_id", "prompt_text"]].itertuples(index=False, name=None))
