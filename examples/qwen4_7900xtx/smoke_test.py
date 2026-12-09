#!/usr/bin/env python3
"""Text smoke test for the experimental Qwen4 2x7900XTX recipe."""
import argparse
import json
import urllib.request


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--url", default="http://127.0.0.1:8000")
    p.add_argument("--max-tokens", type=int, default=64)
    args = p.parse_args()

    with urllib.request.urlopen(args.url + "/health", timeout=30) as r:
        assert r.status == 200
    with urllib.request.urlopen(args.url + "/v1/models", timeout=30) as r:
        models = json.load(r)
    model_id = models["data"][0]["id"]
    print("model:", model_id, "max_model_len:", models["data"][0].get("max_model_len"))

    body = {"model": model_id,
            "messages": [{"role": "user", "content": "Reply exactly: SMOKE OK"}],
            "max_tokens": args.max_tokens, "temperature": 0}
    req = urllib.request.Request(args.url + "/v1/chat/completions",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        o = json.load(r)
    msg = o["choices"][0]["message"]
    print("text:", (msg.get("content") or msg.get("reasoning") or "")[:200])


if __name__ == "__main__":
    main()
