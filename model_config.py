from langchain_ollama import ChatOllama, OllamaLLM
from langchain_openai import ChatOpenAI

MODEL_CONFIG = {
    "ollama_cloud_gemini-3-flash": {
        "chat": {
            "class": "ChatOllama",
            "params": {
                "model": "gemini-3-flash-preview:cloud",
                "base_url": "https://ollama.com"
            }
        }
    },
    "ollama_cloud_gemini-3-pro": {
        "chat": {
            "class": "ChatOllama",
            "params": {
                "model": "gemini-3-pro-preview:latest",
                "base_url": "https://ollama.com"
            }
        }
    },
    "ollama_cloud_kimi-k2.5": {
        "chat": {
            "class": "ChatOllama",
            "params": {
                "model": "kimi-k2.5:cloud",
                "base_url": "https://ollama.com"
            }
        }
    },
    "ollama_cloud_qwen3-vl": {
        "chat": {
            "class": "ChatOllama",
            "params": {
                "model": "qwen3-vl:235b-instruct-cloud",
                "base_url": "https://ollama.com"
            }
        }
    },
    "ollama_cloud_deepseek-v3.2": {
        "chat": {
            "class": "ChatOllama",
            "params": {
                "model": "deepseek-v3.2:cloud",
                "base_url": "https://ollama.com"
            }
        }
    },
    "ollama_cloud_glm-4.7": {
        "chat": {
            "class": "ChatOllama",
            "params": {
                "model": "glm-4.7:cloud",
                "base_url": "https://ollama.com"
            }
        }
    },
    "ollama_cloud_minimax-m2.1": {
        "chat": {
            "class": "ChatOllama",
            "params": {
                "model": "minimax-m2.1:cloud",
                "base_url": "https://ollama.com"
            }
        }
    },
    "openrouter_trinity": {
        "chat": {
            "class": "ChatOpenAI",
            "params": {
                "model": "arcee-ai/trinity-large-preview:free",
                "openai_api_base": "https://openrouter.ai/api/v1"
            }
        }
    }
}

CLASS_MAP = {
    "ChatOllama": ChatOllama,
    "OllamaLLM": OllamaLLM,
    "ChatOpenAI": ChatOpenAI
}


def get_model(provider=None):
    if provider is None:
        provider = next(iter(MODEL_CONFIG))
    config = MODEL_CONFIG[provider]["chat"]
    model_class = CLASS_MAP[config["class"]]
    return model_class(**config["params"])

