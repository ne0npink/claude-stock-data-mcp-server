IMAGE_NAME=data241_group4
BASE_DIR=/app/src
DB_PATH=/app/src/data/stock.db
RAW_DATA_DIR?=$(shell pwd)/data/raw_data

.PHONY: build notebook interactive flask \
	db_create db_load db_rm db_clean db_clean_account db_interactive \
	autodoc tests

# Common docker flags for reusability
COMMON_DOCKER_FLAGS= \
	-v "$(shell pwd):$(BASE_DIR)" \
	-v "$(RAW_DATA_DIR):$(BASE_DIR)/data/raw_data" \
	-e DB_PATH=$(DB_PATH) \
	-e DATA_241_API_KEY

# Base docker run command
DOCKER_RUN=docker compose run --rm $(COMMON_DOCKER_FLAGS) flask-app

build:
	docker compose build

interactive:
	docker compose run --rm flask-app /bin/bash

notebook:
	docker compose run --rm -p 8888:8888 flask-app \
		uv run jupyter notebook --allow-root --no-browser --port=8888 --ip=0.0.0.0

flask:
	docker compose up flask-app

# Database commands
db_create:
	$(DOCKER_RUN) uv run python -m stock_app.data_utils.db_manage db_create

db_load:
	$(DOCKER_RUN) uv run python -m stock_app.data_utils.db_manage db_load

db_rm:
	$(DOCKER_RUN) uv run python -m stock_app.data_utils.db_manage db_rm

db_clean:
	$(DOCKER_RUN) uv run python -m stock_app.data_utils.db_manage db_clean

db_clean_account:
	$(DOCKER_RUN) uv run python -m stock_app.data_utils.db_manage db_clean_account

db_interactive:
	docker compose run --rm -it $(COMMON_DOCKER_FLAGS) flask-app sqlite3 -column -header $$DB_PATH

autodocs:
	docker compose run --rm $(COMMON_DOCKER_FLAGS) -p 4040:4040 flask-app uv run mkdocs serve --dev-addr 0.0.0.0:4040 -f /app/src/api-docs/mkdocs.yml

tests:
	$(DOCKER_RUN) uv run pytest --cov=stock_app /app/src/test/test.py --cov-report=term-missing -v
