from kfp import dsl

@dsl.component(base_image="python:3.11")
def prepare_data_op(dataset_uri: str) -> str:
    return dataset_uri

@dsl.component(base_image="python:3.11")
def finetune_op(training_uri: str, base_model: str) -> str:
    return "gs://models/ft-model"

@dsl.component(base_image="python:3.11")
def eval_op(model_uri: str) -> str:
    return '{"groundedness":0.9}'

@dsl.pipeline(name="finetuning-pipeline")
def pipeline(dataset_uri: str = "gs://datasets/train.jsonl", base_model: str = "mistral"):
    data = prepare_data_op(dataset_uri=dataset_uri)
    model = finetune_op(training_uri=data.output, base_model=base_model)
    eval_op(model_uri=model.output)
