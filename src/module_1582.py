# QwQ 32B (v1.0.4) — Portable CUDA / FP8 Inference Launcher (build 1582c96b)
import os
import json

DEFAULT_STUDIO_CONFIG = {
    "studio": "QwQ 32B",
    "version": "v1.0.4",
    "build_id": "1582c96b",
    "precision": "fp8_e4m3fn",
    "attention_backend": "flash_attention_2",
    "vram_offload_mode": "balanced",
    "listen_host": "127.0.0.1",
    "listen_port": 7861,
}

def load_runtime_config(path: str = "config/settings.json") -> dict:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return DEFAULT_STUDIO_CONFIG
