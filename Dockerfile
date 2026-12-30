FROM python:3.11-slim

WORKDIR /app

COPY app.py index.html ./

EXPOSE 80

CMD ["python", "app.py"]
