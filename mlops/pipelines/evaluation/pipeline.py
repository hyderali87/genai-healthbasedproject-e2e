from kfp import dsl

@dsl.component(base_image="python:3.11")
def replay_eval_op() -> str:
    return '{"relevance":0.91,"safety":0.97}'

@dsl.pipeline(name="continuous-eval-pipeline")
def pipeline():
    replay_eval_op()
