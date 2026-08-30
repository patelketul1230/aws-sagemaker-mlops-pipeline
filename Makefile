.PHONY: help install test deploy destroy ui clean

VENV = .venv
PYTHON = $(VENV)/bin/python3
PIP = $(VENV)/bin/pip
PYTEST = $(VENV)/bin/pytest

help:
	@echo "AWS SageMaker & Bedrock Fine-Tuning MLOps Pipeline"
	@echo "  make install  - Create venv and install dependencies"
	@echo "  make test     - Execute pytest test suite"
	@echo "  make deploy   - Deploy infrastructure via Terraform"
	@echo "  make ui       - Sync config and launch interactive Web UI Playground"
	@echo "  make destroy  - Destroy AWS infrastructure"

install:
	@test -d $(VENV) || python3 -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

test:
	PYTHONPATH=. $(PYTEST) tests/ -v

deploy:
	@echo "Deploying AWS SageMaker & Bedrock MLOps Pipeline via Terraform..."
	cd terraform && terraform init && terraform apply -auto-approve
	@echo "Syncing Web UI configuration with Terraform state..."
	@mkdir -p src/ui
	@ENDPOINT=$$(cd terraform && terraform output -raw api_endpoint 2>/dev/null || echo ""); \
	if [ -n "$$ENDPOINT" ]; then \
		echo "{\"api_endpoint\": \"$$ENDPOINT\"}" > src/ui/config.json; \
		echo "Synced src/ui/config.json with live AWS API Gateway: $$ENDPOINT"; \
	else \
		echo "{\"api_endpoint\": \"http://localhost:8000\"}" > src/ui/config.json; \
		echo "Fallback src/ui/config.json created."; \
	fi

ui:
	@echo "Cleaning port 8080..."
	@fuser -k 8080/tcp > /dev/null 2>&1 || true
	@echo "Syncing Web UI configuration with Terraform state..."
	@mkdir -p src/ui
	@ENDPOINT=$$(cd terraform && terraform output -raw api_endpoint 2>/dev/null || echo ""); \
	if [ -n "$$ENDPOINT" ]; then \
		echo "{\"api_endpoint\": \"$$ENDPOINT\"}" > src/ui/config.json; \
		echo "Synced src/ui/config.json with live AWS API Gateway: $$ENDPOINT"; \
	else \
		echo "{\"api_endpoint\": \"http://localhost:8000\"}" > src/ui/config.json; \
		echo "Using fallback local endpoint in src/ui/config.json"; \
	fi
	PYTHONPATH=. $(PYTHON) src/ui/server.py

destroy:
	cd terraform && terraform destroy -auto-approve
	@rm -f src/ui/config.json

clean:
	rm -rf $(VENV) .pytest_cache .coverage htmlcov lambda_function.zip src/ui/config.json
