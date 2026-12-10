# Put an API behind the gateway

One echo backend behind the gateway: two routes, longest-match routing, a path rewrite, the `404` for unknown paths, the headers added for the backend, and the gateway and access logs.

**Follow the tutorial: [Put an API behind the gateway](https://nocleye.com/docs/tutorials/hello-gateway/)**

Gateway version: `v0.7.1-beta`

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
