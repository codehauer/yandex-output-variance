docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
docker exec -it ollama ollama pull yandex/YandexGPT-5-Lite-8B-instruct-GGUF