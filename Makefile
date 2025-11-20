IMAGE_NAME=data241_group4
BASE_DIR=/app/src
DB_PATH=/app/src/data/stock.db
RAW_DATA_DIR?=$(shell pwd)/data/raw_data


.PHONY: build notebook interactive flask \
	db_create db_load db_rm db_clean db_clean_account db_interactive \
	autodoc tests

COMMON_DOCKER_FLAGS= \
	-v "$(shell pwd):$(BASE_DIR)" \
	-v "$(RAW_DATA_DIR):$(BASE_DIR)/data/raw_data" \
	-e DB_PATH=$(DB_PATH) \
	-e DATA_241_API_KEY

build:
	docker build . -t $(IMAGE_NAME)

interactive: build
	docker run -it \
	$(COMMON_DOCKER_FLAGS) \
	$(IMAGE_NAME) /bin/bash

notebook: build
	docker run -it -p 8888:8888 \
	$(COMMON_DOCKER_FLAGS) \
	$(IMAGE_NAME) \
	uv run jupyter notebook --allow-root --no-browser \
	--port 8888 --ip=0.0.0.0

flask: build
	docker run -p 4000:5000 \
	$(COMMON_DOCKER_FLAGS) \
	$(IMAGE_NAME) \
	uv run python flask_app.py

db_create: build
	docker run $(COMMON_DOCKER_FLAGS) $(IMAGE_NAME) \
		uv run python -m stock_app.data_utils.db_manage db_create

db_load: build
	docker run $(COMMON_DOCKER_FLAGS) $(IMAGE_NAME) \
		uv run python -m stock_app.data_utils.db_manage db_load

db_rm: build
	docker run $(COMMON_DOCKER_FLAGS) $(IMAGE_NAME) \
		uv run python -m stock_app.data_utils.db_manage db_rm

db_clean: build
	docker run $(COMMON_DOCKER_FLAGS) $(IMAGE_NAME) \
		uv run python -m stock_app.data_utils.db_manage db_clean

db_clean_account: build
	docker run $(COMMON_DOCKER_FLAGS) $(IMAGE_NAME) \
		uv run python -m stock_app.data_utils.db_manage db_clean_account

db_interactive: build
	docker run -it $(COMMON_DOCKER_FLAGS) $(IMAGE_NAME) \
	sqlite3 -column -header $(DB_PATH)

autodocs: build
	docker run -it -p 4040:4040 \
	$(COMMON_DOCKER_FLAGS) \
	$(IMAGE_NAME) \
	uv run mkdocs serve --dev-addr 0.0.0.0:4040 -f /app/src/api-docs/mkdocs.yml

tests: build
	docker run $(COMMON_DOCKER_FLAGS) $(IMAGE_NAME) \
		uv run pytest --cov=stock_app /app/src/test/test.py --cov-report=term-missing -v
