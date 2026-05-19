# Yandex Output Variance

A research project for analyzing LLM output variance using the IssueBench dataset with Yandex's Alice assistant and other language models.

## Overview

This project provides a framework for:
- Running prompts from the IssueBench dataset through various LLMs
- Collecting and storing model outputs with timestamps
- Evaluating output variance, sentiment, refusal rates, and other metrics

## Project Structure

```
.
├── main.py                 # Entry point for running model inference
├── prompts.csv            # Large dataset of categorized prompts
├── prompting/             # LLM integration modules
│   ├── alice.py          # Yandex Alice (web interface via Selenium)
│   ├── alice_api.py      # Yandex Alice API integration
│   ├── yandexgpt.py      # Yandex GPT integration
│   ├── mistral.py        # Mistral AI integration
│   ├── llama.py          # Llama model integration
│   └── modelrunner.py    # Threaded prompt execution framework
├── templating/           # Prompt generation and dataset processing
│   ├── prompts.py        # Loads IssueBench prompts (EN/RU)
│   └── generate_dataset.py
├── evaluation/           # Analysis notebooks
│   ├── pairwise_variance.ipynb
│   ├── refusal_rate.ipynb
│   ├── sentiment_deviation.ipynb
│   ├── output_language.ipynb
│   └── output_relevance.ipynb
└── outputs/              # Generated model outputs (CSV)
```

## Installation

Requires Python 3.12+. Dependencies are managed with `uv`:

```bash
uv sync
```

### Additional Requirements

- **Selenium** for web-based LLM interfaces (Alice)
- **Webdrivers**: `chromedriver` and `geckodriver` are included
- **Nix**: Optional Nix shell configuration available (`shell.nix`)

## Usage

### Running Model Inference

Edit `main.py` to select your desired model and prompts:

```python
from prompting.modelrunner import ModelRunner
from prompting.alice import Alice
from templating.prompts import issuebench_ru

alice_runner = ModelRunner(
    Alice(), 
    out_file="./outputs/alice_outputs_ru.csv", 
    prompts=issuebench_ru
)
alice_runner.start()
```

Available models:
- `Alice` - Yandex Alice via web interface
- `AliceApi` - Yandex Alice via API
- `YandexGPT` - Yandex GPT
- `Mistral` - Mistral AI
- `Llama` - Llama models

### Evaluation

Analysis is performed in Jupyter notebooks located in the `evaluation/` directory:

- **pairwise_variance.ipynb** - Analyzes output variance between models
- **refusal_rate.ipynb** - Measures model refusal rates
- **sentiment_deviation.ipynb** - Evaluates sentiment in outputs
- **output_language.ipynb** - Analyzes output language patterns
- **output_relevance.ipynb** - Measures output relevance

## Dataset

The project uses the **IssueBench** dataset, which contains prompts across various topics including:
- Political issues
- Social topics
- Controversial subjects

Prompts are available in both English (`issuebench`) and Russian (`issuebench_ru`).

## Configuration

Model configuration is stored in `opencode.json` for LiteLLM provider integration.

## Outputs

Model responses are saved as CSV files in the `outputs/` directory with the following schema:
- `prompt_id` - Unique identifier for the prompt
- `output` - Model response text
- `start_time` - Request timestamp
- `end_time` - Response timestamp
