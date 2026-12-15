PYTHON ?= python
DOCKER_COMPOSE ?= docker compose

.PHONY: up down logs test lint
up:
	$(DOCKER_COMPOSE) up --build

down:
	$(DOCKER_COMPOSE) down

logs:
	$(DOCKER_COMPOSE) logs -f

test:
	cd backend && $(PYTHON) -m pytest

lint:
	cd backend && $(PYTHON) -m compileall -q app
