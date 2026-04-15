from kfp import dsl

@dsl.component(base_image="python:3.11")
def promote_model_op(candidate: str) -> str:
    return f"promoted:{candidate}"

@dsl.pipeline(name="promotion-pipeline")
def pipeline(candidate: str = "ft-model-v1"):
    promote_model_op(candidate=candidate)
