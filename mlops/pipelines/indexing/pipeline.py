from kfp import dsl

@dsl.component(base_image="python:3.11")
def publish_index_op(embedding_uri: str) -> str:
    return "index-v1"

@dsl.pipeline(name="indexing-pipeline")
def pipeline(embedding_uri: str = "gs://curated/embeddings.jsonl"):
    publish_index_op(embedding_uri=embedding_uri)
