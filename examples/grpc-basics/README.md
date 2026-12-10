# Put a gRPC service behind the gateway

A public and a JWT-protected gRPC method, gRPC statuses answered by the gateway, a server stream ended with `UNAUTHENTICATED` `credential expired` when its token expires, and the gRPC fields of the access log.

**Follow the tutorial: [Put a gRPC service behind the gateway](https://nocleye.com/docs/tutorials/grpc-basics/)**

Gateway version: `v0.7.1-beta`

## Run it

Requires Docker with Compose, `curl`, `python3`.

```sh
mkdir -p auths
python3 -c "import secrets; print(secrets.token_hex(32))" > auths/hs256.key
docker compose up --build
```

Call the service from a second terminal with `docker compose run --rm grpcurl ...`, as the tutorial shows. Stop everything with `docker compose down`.

## Files

| File | What it is |
|---|---|
| `gateway.yaml` | The gateway config |
| `docker-compose.yml` | The gateway, the gRPC backend, the token service and grpcurl |
| [`../apps/grpc-echo`](../apps/grpc-echo/) | The gRPC echo backend and its proto |
| [`../apps/token-service`](../apps/token-service/) | Signs tokens, a stand-in for a login service |
