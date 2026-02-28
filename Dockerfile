# base image — slim keeps it lightweight
FROM python:3.11-slim

# set working directory inside container
WORKDIR /app

# copy requirements first — Docker caches this layer
# so pip install only reruns when requirements.txt changes
COPY requirements.txt .

# install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# copy rest of project into container
COPY . .

# expose FastAPI port
EXPOSE 8000

# start FastAPI when container runs
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]