# syntax=docker/dockerfile:1
FROM python:3.9-alpine
WORKDIR /code
RUN apk add git gcc g++
RUN pip install numpy reedsolo flake8 pytest fastapi
CMD ["python"]
