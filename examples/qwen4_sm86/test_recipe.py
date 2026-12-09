"""Static checks for the Qwen4 2x3090 recipe."""
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent


class RecipeTest(unittest.TestCase):
    def test_qwen4_image(self):
        text = (ROOT / "Dockerfile").read_text()
        self.assertIn("vllm/vllm-openai:qwen4", text)

    def test_sm86_flags(self):
        text = (ROOT / "serve.sh").read_text()
        for flag in (
            "--tensor-parallel-size",
            "--max-model-len",
            "--kv-cache-dtype",
            "--engram-config",
            "--language-model-only",
        ):
            self.assertIn(flag, text)

    def test_two_gpu_mount(self):
        text = (ROOT / "compose.yaml").read_text()
        self.assertIn('device_ids: ["2", "3"]', text)
        self.assertIn("shm_size", text)


if __name__ == "__main__":
    unittest.main()
