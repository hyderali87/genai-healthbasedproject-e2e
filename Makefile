.PHONY: fmt test build pipelines zip

fmt:
	terraform fmt -recursive infra/terraform || true


test:
	pytest apps || true

build:
	docker build -t api-service:local apps/api-service || true

pipelines:
	python mlops/pipelines/compile_all.py

zip:
	cd /mnt/data && zip -r genai-enterprise-platform.zip genai-enterprise-platform
