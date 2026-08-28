.PHONY: help up down build logs test test-api test-web lint migrate seed clean

COMPOSE = docker compose -f infrastructure/docker-compose.yml --env-file .env -p ai-research

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

up: ## Start all services
	$(COMPOSE) up -d

up-build: ## Build and start all services
	$(COMPOSE) up -d --build

down: ## Stop all services
	$(COMPOSE) down

build: ## Build all Docker images
	$(COMPOSE) build

logs: ## Show logs (follow mode)
	$(COMPOSE) logs -f

logs-api: ## Show API logs
	$(COMPOSE) logs -f api

logs-web: ## Show web logs
	$(COMPOSE) logs -f web

test: test-api test-web ## Run all tests

test-api: ## Run backend tests
	$(COMPOSE) exec api pytest tests/ -v

test-web: ## Run frontend tests
	$(COMPOSE) exec web npm test

lint: ## Run linters
	$(COMPOSE) exec api ruff check app/
	$(COMPOSE) exec web npm run lint

migrate: ## Run database migrations
	$(COMPOSE) exec api alembic upgrade head

migrate-create: ## Create a new migration (usage: make migrate-create MSG="description")
	$(COMPOSE) exec api alembic revision --autogenerate -m "$(MSG)"

seed: ## Seed demo data
	$(COMPOSE) exec api python -m infrastructure.scripts.seed_demo

shell-api: ## Open shell in API container
	$(COMPOSE) exec api bash

shell-db: ## Open psql shell
	$(COMPOSE) exec postgres psql -U researcher -d ai_research

clean: ## Remove all containers, volumes, and images
	$(COMPOSE) down -v --rmi local
