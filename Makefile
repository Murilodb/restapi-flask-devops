APP = reestapi

lint: 
	@echo "Running linting..."
	@flake8 . --exclude .venv
	

teste: lint
	@echo "Running tests..."
	@pytest -v --disable-warnings --maxfail=1


compose: teste
	@echo "Running docker compose..."
	docker compose up --build