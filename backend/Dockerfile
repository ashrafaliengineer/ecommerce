FROM python:3.11-slim

WORKDIR /app

COPY ./requirements.txt ./requirements.txt

RUN pip3 install --upgrade pip \
    && pip3 install -r requirements.txt

COPY . .

EXPOSE 8000:8000

CMD [ "python3", "main.py" ]