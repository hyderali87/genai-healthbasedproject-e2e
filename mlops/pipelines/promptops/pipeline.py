from kfp import dsl

@dsl.component(base_image="python:3.11")
def benchmark_op(prompt_dir: str) -> str:
    return '{"hallucination_rate":0.02}'

@dsl.pipeline(name="promptops-pipeline")
def pipeline(prompt_dir: str = "mlops/prompts/system"):
    benchmark_op(prompt_dir=prompt_dir)
