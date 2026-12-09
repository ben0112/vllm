"""Static checks for the 2x3090 recipe (no GPU required)."""
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent


class RecipeTest(unittest.TestCase):
    def test_dockerfile_uses_v035(self):
        text = (ROOT / "Dockerfile").read_text()
        self.assertIn("vllm/vllm-openai:v0.35.0", text)

    def test_serve_has_required_flags(self):
        text = (ROOT / "serve.sh").read_text()
        for flag in (
            "--tensor-parallel-size",
            "--max-model-len",
            "--max-num-seqs",
            "--max-num-batched-tokens",
            "--reasoning-parser",
            "--tool-call-parser",
        ):
            self.assertIn(flag, text)

    def test_default_context_4k(self):
        text = (ROOT / "serve.sh").read_text()
        self.assertIn('MAX_MODEL_LEN="${MAX_MODEL_LEN:-4096}"', text)

    def test_compose_is_two_gpu(self):
        text = (ROOT / "compose.yaml").read_text()
        self.assertIn('device_ids: ["2", "3"]', text)


if __name__ == "__main__":
    unittest.main()
