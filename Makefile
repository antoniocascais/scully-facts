.PHONY: build run stop rm logs dev clean ship

VPS_HOST ?= claude-vps
GIT_SHA := $(shell git rev-parse --short HEAD)
TARBALL := scully-facts-images.tar

build:
	docker-compose build

run:
	docker-compose up -d

stop:
	docker-compose stop

rm:
	docker-compose down -v

logs:
	docker-compose logs -f

dev:
	cd backend && uvicorn main:app --reload --port 8000

clean: rm
	docker system prune -f

ship:
	docker build -t scully-facts-frontend:$(GIT_SHA) ./frontend
	docker build -t scully-facts-backend:$(GIT_SHA) ./backend
	docker save scully-facts-frontend:$(GIT_SHA) scully-facts-backend:$(GIT_SHA) -o $(TARBALL)
	scp $(TARBALL) $(VPS_HOST):/tmp/
	@echo ""
	@echo "=== Shipped $(GIT_SHA) ==="
	@echo ""
	@echo "Import:"
	@echo "  ssh $(VPS_HOST) 'sudo ctr -n k8s.io images import /tmp/$(TARBALL)'"
	@echo ""
	@echo "Verify:"
	@echo "  ssh $(VPS_HOST) 'sudo ctr -n k8s.io images ls -q | grep scully'"
	@echo ""
	rm $(TARBALL)
