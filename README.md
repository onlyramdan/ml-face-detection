# LINOVHR - ML FACERECOGNATION

## TECH STACK
- Deepface Model
- Fast API

## HOW TO RUN

```bash
#build image
docker compose build

#run with log
docker compose up 
```

## MIGRATION

```bash
docker-compose run --rm -v ${PWD}/migrations:/app/migrations app alembic revision --autogenerate -m "enable uuid-ossp extention"
```