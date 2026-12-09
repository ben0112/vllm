"""Static checks for the experimental Qwen4 2x7900XTX recipe."""
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent


class RecipeTest(unittest.TestCase):
    def test_rocm_image(self):
        text = (ROOT / "Dockerfile").read_text()
        self.assertIn("vllm/vllm-openai-rocm:qwen4", text)

    def test_flags(self):
        text = (ROOT / "serve.sh").read_text()
        for flag in ("--tensor-parallel-size", "--language-model-only",
                     "--max-model-len", "--distributed-executor-backend"):
            self.assertIn(flag, text)

    def test_amd_devices(self):
        text = (ROOT / "compose.yaml").read_text()
        self.assertIn("/dev/kfd", text)
        self.assertIn("/dev/dri", text)


if __name__ == "__main__":
    unittest.main()
