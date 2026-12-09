# Official vLLM v0.35.0; no vendored community kernels in this initial recipe.
# The upstream release contains the Ampere/SM86 Inkling path (#69165).
FROM vllm/vllm-openai:v0.35.0

COPY serve.sh /usr/local/bin/serve-inkling2-sm86
RUN chmod +x /usr/local/bin/serve-inkling2-sm86

ENTRYPOINT ["/usr/local/bin/serve-inkling2-sm86"]
