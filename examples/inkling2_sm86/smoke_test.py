#!/usr/bin/env python3
"""Smoke test for the 2x3090 Inkling-2-Mini recipe.

Usage:
  python smoke_test.py --url http://127.0.0.1:8000
  python smoke_test.py --url http://127.0.0.1:8000 --image /path/to.png
"""
import argparse
import base64
import json
import urllib.request


def post(url: str, payload: dict, timeout: int = 600) -> dict:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--url", default="http://127.0.0.1:8000")
    p.add_argument("--image")
    p.add_argument("--max-tokens", type=int, default=64)
    args = p.parse_args()

    with urllib.request.urlopen(args.url + "/health", timeout=30) as r:
        assert r.status == 200, r.status

    with urllib.request.urlopen(args.url + "/v1/models", timeout=30) as r:
        models = json.load(r)
    model_id = models["data"][0]["id"]
    print("model:", model_id, "max_model_len:", models["data"][0].get("max_model_len"))

    text = post(args.url + "/v1/chat/completions", {
        "model": model_id,
        "messages": [{"role": "user", "content": "Reply exactly: SMOKE OK"}],
        "max_tokens": 16,
        "temperature": 0,
    })
    choice = text["choices"][0]["message"]
    content = choice.get("content") or choice.get("reasoning") or ""
    print("text:", content[:120].replace("\n", " "))

    if args.image:
        with open(args.image, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        image = post(args.url + "/v1/chat/completions", {
            "model": model_id,
            "messages": [{"role": "user", "content": [
                {"type": "text", "text": "Describe the image briefly."},
                {"type": "image_url", "image_url": {"url": "data:image/png;base64," + b64}},
            ]}],
            "max_tokens": args.max_tokens,
            "temperature": 0,
        })
        msg = image["choices"][0]["message"]
        out = msg.get("content") or msg.get("reasoning") or ""
        print("image:", out[:240].replace("\n", " "))


if __name__ == "__main__":
    main()
