# Share a rate limit across gateways

Two gateway instances share one limit in Redis: `State: Database`, the Redis key, counts that survive a restart, and `FailMode: closed` when Redis is down.

**Follow the tutorial: [Share a rate limit across gateways](https://nocleye.com/docs/tutorials/shared-rate-limit/)**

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
| `docker-compose.yml` | Two gateways, Redis and the backend |
| [`../apps/echo`](../apps/echo/) | The echo backend, shared by every example |
