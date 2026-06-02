# Stage 1: Build
FROM node:18 AS build

WORKDIR /app

# Install protoc
RUN apt-get update && apt-get install -y protobuf-compiler

# Install protoc-gen-grpc-web
RUN curl -sL https://github.com/grpc/grpc-web/releases/download/1.5.0/protoc-gen-grpc-web-1.5.0-linux-x86_64 -o /usr/local/bin/protoc-gen-grpc-web \
    && chmod +x /usr/local/bin/protoc-gen-grpc-web

# Install protoc-gen-js
RUN npm install -g protoc-gen-js

# Copy package.json and install dependencies
COPY web/package.json web/
WORKDIR /app/web
RUN npm install

WORKDIR /app
# Copy proto definition
COPY auth.proto .

# Compile protobufs for JS and gRPC-Web
RUN mkdir -p web/src
RUN protoc -I=. auth.proto \
  --js_out=import_style=commonjs,binary:web/src \
  --grpc-web_out=import_style=commonjs,mode=grpcwebtext:web/src

# Copy web files
COPY web/ web/

# Build webpack
WORKDIR /app/web
RUN npm run build

# Stage 2: Serve
FROM nginx:alpine
COPY --from=build /app/web/index.html /usr/share/nginx/html/
COPY --from=build /app/web/style.css /usr/share/nginx/html/
COPY --from=build /app/web/dist/ /usr/share/nginx/html/dist/
EXPOSE 80
