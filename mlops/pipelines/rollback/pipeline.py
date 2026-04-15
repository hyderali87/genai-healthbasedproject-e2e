from kfp import dsl

@dsl.component(base_image="python:3.11")
def rollback_op(target: str) -> str:
    return f"rolled-back:{target}"

@dsl.pipeline(name="rollback-pipeline")
def pipeline(target: str = "ft-model-v0"):
    rollback_op(target=target)
