# python-redis-agent-memory-server

Update `module/agent-memory-client/agent_memory_client/models.py` and `module/agent_memory_server/models.py`:

```diff
ModelNameLiteral = Literal[
+ "gpt-oss:20b",
+ "mxbai-embed-large"
```


Update `module/agent_memory_server/config.py`:

```diff
MODEL_CONFIGS = {
    # OpenAI Models
    "gpt-oss:20b": ModelConfig(
        provider=ModelProvider.OPENAI,
        name="gpt-oss:20b",
        max_tokens=131072,
        embedding_dimensions=1024,
    ),
    "mxbai-embed-large": ModelConfig(
        provider=ModelProvider.OPENAI,
        name="mxbai-embed-large",
        max_tokens=131072,
        embedding_dimensions=1024,
    ),
}
```

Update `module/agent_memory_server/vectorstore_factory.py`:

Replace
```
            from langchain_openai import OpenAIEmbeddings

            if settings.openai_api_key is not None:
                api_key = SecretStr(settings.openai_api_key)
                return OpenAIEmbeddings(
                    model=settings.embedding_model,
                    api_key=api_key,
                )
            # Default: handle API key from environment
            return OpenAIEmbeddings(
                model=settings.embedding_model,
            )

```
with
```
            from langchain_ollama import OllamaEmbeddings
            return OllamaEmbeddings(
                model=settings.embedding_model,
            )
```
