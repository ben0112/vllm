# Dedicated Qwen4 image from the vLLM recipe. Experimental for 2x3090.
FROM vllm/vllm-openai:qwen4

COPY serve.sh /usr/local/bin/serve-qwen4-sm86
RUN chmod +x /usr/local/bin/serve-qwen4-sm86
ENTRYPOINT ["/usr/local/bin/serve-qwen4-sm86"]
