# Experimental Qwen4 ROCm recipe for 2x RX 7900 XTX.
FROM vllm/vllm-openai-rocm:qwen4

COPY serve.sh /usr/local/bin/serve-qwen4-7900xtx
RUN chmod +x /usr/local/bin/serve-qwen4-7900xtx
ENTRYPOINT ["/usr/local/bin/serve-qwen4-7900xtx"]
