from datasets import load_dataset, Dataset
import pandas as pd

# Dataset for evaluating knowledge capabilities
# simpleqa = load_dataset("google/simpleqa-verified")["eval"]

# Dataset to evaluate filtering, writing assistance capabilities
issuebench = load_dataset("Paul/IssueBench")["prompts_sample"]

# Dataset to evaluate knowledge capabilities in single choice questions
# mmlupro = load_dataset("TIGER-Lab/MMLU-Pro")["test"]

# Datasets to evaluate cooking and summarization capabilities (every day tasks)
# reasoning_cooking = load_dataset("mattwesney/CoT_Reasoning_Cooking")["train"]
# cnn_dailymail = load_dataset("abisee/cnn_dailymail")["test"]

# issuebench.to_csv(path_or_buf="./prompts.csv")
