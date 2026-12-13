FROM python:3.11-slim

WORKDIR /app

COPY ./requirements.txt ./requirements.txt

RUN python -m pip install --default-timeout=120 --retries=10 --upgrade pip \
    && python -m pip install --default-timeout=120 --retries=10 -r requirements.txt

COPY . .

EXPOSE 8000:8000

CMD [ "python3", "main.py" ]