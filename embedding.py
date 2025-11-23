# from langchain_openai import OpenAIEmbeddings
from langchain_ollama import OllamaEmbeddings

# embeddings = OpenAIEmbeddings(
# api_key="ollama",
# base_url="http://localhost:11434/v1",
# model="mxbai-embed-large",
# dimensions=1024,
# )

# print(embeddings.embed_query("hello world"))
# print(embeddings.embed_documents(["hello world this is amazing"]))
# print(
# openai_client.embeddings.create(
# model="mxbai-embed-large", input="hello world this is amazing"
# )
# )

embeddings = OllamaEmbeddings(model="mxbai-embed-large")
print(embeddings.embed_query("hello"))
