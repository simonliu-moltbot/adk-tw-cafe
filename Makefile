IMAGE_NAME := adk-tw-cafe
CONTAINER_NAME := adk-tw-cafe-container

.PHONY: build run stop clean dev

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run -d --name $(CONTAINER_NAME) -p 8000:8000 --env-file .env $(IMAGE_NAME)

stop:
	docker stop $(CONTAINER_NAME) || true
	docker rm $(CONTAINER_NAME) || true

clean: stop
	docker rmi $(IMAGE_NAME) || true

dev:
	adk web tw_cafe/agent.py --reload
