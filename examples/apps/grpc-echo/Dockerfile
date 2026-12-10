FROM python:3.14-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY echo.proto app.py ./
# generate echo_pb2.py and echo_pb2_grpc.py from the proto
RUN python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. echo.proto

EXPOSE 50051
CMD ["python", "-u", "app.py"]
