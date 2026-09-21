FROM python:3.14-alpine
WORKDIR /app
COPY main.py /app
CMD ["python", "main.py"]
