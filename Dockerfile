FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt ./

RUN pip install -r requirements.txt

COPY . /app

# Keep logs and state in /data so user can mount a volume there
VOLUME ["/warehouse/data"]
