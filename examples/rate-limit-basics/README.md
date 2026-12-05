# Rate limits: global and route limits

A client ID rule, a global limit and a route limit, how the `Cascade` and `Strict` modes combine them, and the `429` in the access log.

**Follow the tutorial: [Rate limits: global and route limits](https://nocleye.com/docs/tutorials/rate-limit-basics/)**

Gateway version: `v0.7.0-beta`

## Run it

Requires Docker with Compose, `curl`.

```sh
docker compose up --build
```

Send requests from a second terminal, as the tutorial shows. Stop everything with `docker compose down`.

## Files

| File | What it is |
|---|---|
| `gateway.yaml` | The gateway config |
| `docker-compose.yml` | The gateway and the backend |
| [`../apps/echo`](../apps/echo/) | The echo backend, shared by every example |
