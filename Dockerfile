FROM python:3.11-slim

WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Compile protobufs
RUN python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. auth.proto

EXPOSE 50051

ENTRYPOINT ["python", "server.py"]
