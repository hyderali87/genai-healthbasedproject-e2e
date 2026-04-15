from pathlib import Path
print("Compile KFP pipelines from mlops/pipelines/*/pipeline.py here")
for p in Path("mlops/pipelines").glob("*/pipeline.py"):
    print(f"Found pipeline: {p}")
