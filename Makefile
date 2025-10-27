IMAGE_NAME=data241
BASE_DIR=/app/src


.PHONY: build notebook interactive flask

build:
	docker build . -t $(IMAGE_NAME)

interactive: build
	docker run -it \
	-v "$(shell pwd):$(BASE_DIR)" \
	$(IMAGE_NAME) /bin/bash

notebook: build
	docker run -it -p 8888:8888 \
	-v "$(shell pwd):$(BASE_DIR)" \
	$(IMAGE_NAME) \
	uv run jupyter notebook --allow-root --no-browser \
	--port 8888 --ip=0.0.0.0

flask: build
	docker run -p 4000:5000 \
	-v "$(shell pwd):$(BASE_DIR)" \
	-v "$(RAW_DATA_DIR):$(BASE_DIR)/data" \
	-e DATA_241_API_KEY \
	-e RAW_DATA_DIR="$(BASE_DIR)/data" \
	$(IMAGE_NAME) \
	uv run python src/app.py 