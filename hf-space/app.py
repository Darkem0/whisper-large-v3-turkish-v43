"""A/B comparison over the same audio and decode settings."""
import os
from functools import lru_cache

import gradio as gr
from huggingface_hub import snapshot_download
from transcribe import load_model, transcribe

PRIMARY = ("V43 · formatting fine-tune", os.environ.get(
    "HF_MODEL_ID", "darkem0/whisper-large-v3-turkish-v43"), os.environ.get("HF_MODEL_REVISION"))
BASELINE = ("Original OpenAI Large-v3 Turbo", "openai/whisper-large-v3-turbo",
            os.environ.get("HF_TURBO_REVISION", "41f01f3fe87f28c78e2fbf8b568835947dd65ed9"))
V41 = ("V41 Turbo", os.environ.get("HF_V41_MODEL_ID"), os.environ.get("HF_V41_REVISION"))


@lru_cache(maxsize=1)
def engine(repo, revision):
    if not revision:
        raise gr.Error("Configure a pinned model revision in the Space settings.")
    location = snapshot_download(repo, revision=revision, allow_patterns=[
        "config.json", "generation_config.json", "preprocessor_config.json",
        "tokenizer*.json", "vocab.json", "merges.txt", "normalizer.json",
        "added_tokens.json", "special_tokens_map.json", "model.safetensors",
    ])
    return load_model(location, "auto")


def compare(audio, model_label):
    if not audio:
        raise gr.Error("Choose an audio file.")
    _, repo, revision = V41 if model_label == V41[0] else PRIMARY
    engine.cache_clear()
    first = transcribe(engine(repo, revision), audio)["text"]
    engine.cache_clear()
    second = transcribe(engine(BASELINE[1], BASELINE[2]), audio)["text"]
    return first, second


gr.Interface(
    fn=compare,
    inputs=[gr.Audio(type="filepath", sources=["upload", "microphone"]),
            gr.Dropdown([PRIMARY[0]] + ([V41[0]] if V41[1] else []), value=PRIMARY[0])],
    outputs=[gr.Textbox(label="Selected Turkish checkpoint"), gr.Textbox(label=BASELINE[0])],
    title="Whisper Large-v3 Turkish · A/B transcription",
).queue(default_concurrency_limit=1).launch()
