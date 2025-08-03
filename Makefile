IMAGE_NAME := linov-face-recognition:latest
BUILDX_BUILDER := mybuilder
CACHE_DIR := $(shell echo %TEMP% | sed 's/\\/\//g')/.buildx-cache

.PHONY: setup-builder
setup-builder:
	@if not exist $(BUILDX_BUILDER).lock ( \
		docker buildx create --name $(BUILDX_BUILDER) --use && \
		echo created > $(BUILDX_BUILDER).lock \
	) else ( \
		echo Builder "$(BUILDX_BUILDER)" already exists. Skipping... \
	)

.PHONY: setup-cache
setup-cache:
	@if not exist "$(CACHE_DIR)" mkdir "$(CACHE_DIR)"

.PHONY: build
build:
	docker buildx build --builder $(BUILDX_BUILDER) \
		--tag $(IMAGE_NAME) \
		--build-arg BUILDKIT_INLINE_CACHE=1 \
		--cache-from=type=local,src=$(CACHE_DIR) \
		--cache-to=type=local,dest=$(CACHE_DIR),mode=max \
		--load \
		.

.PHONY: run
run:
	docker compose up -d --build

.PHONY: stop
stop:
	docker compose down


.PHONY: clean-cache
clean-cache:
	@if exist "$(CACHE_DIR)" rmdir /s /q "$(CACHE_DIR)"

.PHONY: clean-builder
clean-builder:
	@docker buildx rm $(BUILDX_BUILDER) || exit /b 0
	@if exist $(BUILDX_BUILDER).lock del $(BUILDX_BUILDER).lock
