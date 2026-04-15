from kfp import dsl

@dsl.component(base_image="python:3.11")
def chunk_op(input_uri: str) -> str:
    return "gs://curated/chunks.jsonl"

@dsl.component(base_image="python:3.11")
def embed_op(chunk_uri: str) -> str:
    return "gs://curated/embeddings.jsonl"

@dsl.pipeline(name="embedding-pipeline")
def pipeline(input_uri: str = "gs://curated/doc.jsonl"):
    chunks = chunk_op(input_uri=input_uri)
    embed_op(chunk_uri=chunks.output)
