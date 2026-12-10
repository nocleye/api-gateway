# Protect a route with a JWT

The gateway checks an `HS256` JWT before the request reaches the backend: the `401` for missing, forged and expired tokens, identity headers for the backend, and `auth_result` in the access log.

**Follow the tutorial: [Protect a route with a JWT](https://nocleye.com/docs/tutorials/jwt-auth-basics/)**

Gateway version: `v0.7.1-beta`

## Run it

Requires Docker with Compose, `curl`, `python3` (to create the secret).

Create the secret first, it is not in the repository:

```sh
mkdir -p auths
python3 -c "import secrets; print(secrets.token_hex(32))" > auths/hs256.key
```

```sh
docker compose up --build
```

Send requests from a second terminal, as the tutorial shows. Stop everything with `docker compose down`.

## Files

| File | What it is |
|---|---|
| `gateway.yaml` | The gateway config |
| `docker-compose.yml` | The gateway, the backend and the token service |
| [`../apps/echo`](../apps/echo/) | The echo backend, shared by every example |
| [`../apps/token-service`](../apps/token-service/) | Signs tokens, a stand-in for a login service |
