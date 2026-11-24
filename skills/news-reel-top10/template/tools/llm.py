"""One door to whichever AI writes the script, so the pipeline is not tied to one vendor.

  LLM=gemini                       default: Google Gemini, key in GEMINI_API_KEY or the secret store's gemini_api_key
  LLM=claude                       the `claude` CLI (uses its own login)
  LLM=openai  LLM_MODEL=…          any OpenAI-compatible server: OPENAI_BASE_URL + OPENAI_API_KEY
                                     Ollama:  OPENAI_BASE_URL=http://localhost:11434/v1  LLM_MODEL=qwen2.5:14b
                                     Gemini:  OPENAI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai
  LLM=anthropic LLM_MODEL=…        ANTHROPIC_API_KEY

Keys come from the environment, so run under `secret run <name> -- …` and they never show.
"""

import json
import os
import re
import subprocess

import requests

PROVIDER = os.environ.get("LLM", "gemini")
MODEL = os.environ.get("LLM_MODEL", "")


def ask(prompt: str) -> str:
    if PROVIDER == "claude":
        cmd = ["claude", "-p", "--model", MODEL or "sonnet", "--output-format", "text"]
        p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=900)
        if p.returncode:
            raise SystemExit(f"claude CLI failed: {(p.stdout + p.stderr).strip()[:300]}")
        return p.stdout
    if PROVIDER == "anthropic":
        r = requests.post("https://api.anthropic.com/v1/messages", timeout=900, headers={
            "x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"},
            json={"model": MODEL or "claude-sonnet-5-5", "max_tokens": 16000, "messages": [{"role": "user", "content": prompt}]})
        r.raise_for_status()
        return r.json()["content"][0]["text"]
    if PROVIDER == "gemini":
        key = os.environ.get("GEMINI_API_KEY") or os.environ.get("gemini_api_key")
        if not key:
            raise SystemExit("no Gemini key: the user runs `secret set gemini_api_key` (free key at aistudio.google.com)")
        os.environ.update(OPENAI_BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai", OPENAI_API_KEY=key)
        globals()["MODEL"] = MODEL or "gemini-2.5-flash"
    base = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    r = requests.post(f"{base}/chat/completions", timeout=900,
                      headers={"Authorization": f"Bearer {os.environ.get('OPENAI_API_KEY', 'none')}"},
                      json={"model": MODEL, "messages": [{"role": "user", "content": prompt}], "temperature": 0.2})
    if not r.ok:
        raise SystemExit(f"{PROVIDER} HTTP {r.status_code}: {r.text[:300]}")
    return r.json()["choices"][0]["message"]["content"]


def ask_json(prompt: str):
    """The answer's first JSON value; asks once more if the model wrapped or broke it."""
    for _ in range(2):
        text = ask(prompt + "\n\nAnswer with JSON only, no prose, no code fence.")
        m = re.search(r"[\[{].*[\]}]", text, re.S)
        try:
            return json.loads(m.group(0) if m else text)
        except json.JSONDecodeError:
            prompt += "\n\nYour previous answer was not valid JSON."
    raise SystemExit(f"{PROVIDER} returned no valid JSON: {text[:300]}")
