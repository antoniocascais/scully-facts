.PHONY: build run stop rm logs dev clean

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
