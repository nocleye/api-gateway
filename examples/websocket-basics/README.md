# Put a WebSocket behind the gateway

A public and a JWT-protected WebSocket route, the `426` and `401` at the handshake, the tunnel closed with `1008` `credential_expired` when the token expires, and the stream fields of the access log.

**Follow the tutorial: [Put a WebSocket behind the gateway](https://nocleye.com/docs/tutorials/websocket-basics/)**

Gateway version: `v0.7.1-beta`

## Run it

Requires Docker with Compose, `curl`, `python3`.

```sh
mkdir -p auths
python3 -c "import secrets; print(secrets.token_hex(32))" > auths/hs256.key
docker compose up --build
```

Open the WebSockets from a second terminal with `docker compose run --rm client ...`, as the tutorial shows. Stop everything with `docker compose down`.

## Files

| File | What it is |
|---|---|
| `gateway.yaml` | The gateway config |
| `docker-compose.yml` | The gateway, the WebSocket backend, the token service and the client |
| [`../apps/ws-echo`](../apps/ws-echo/) | The WebSocket echo backend and the client |
| [`../apps/token-service`](../apps/token-service/) | Signs tokens, a stand-in for a login service |
