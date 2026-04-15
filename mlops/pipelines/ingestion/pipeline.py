from kfp import dsl

@dsl.component(base_image="python:3.11")
def dlp_scan_op(input_uri: str) -> str:
    return input_uri

@dsl.component(base_image="python:3.11")
def metadata_op(input_uri: str) -> str:
    return '{"status":"ok"}'

@dsl.pipeline(name="ingestion-pipeline")
def pipeline(input_uri: str = "gs://raw/sample.pdf"):
    scanned = dlp_scan_op(input_uri=input_uri)
    metadata_op(input_uri=scanned.output)
