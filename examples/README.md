# Examples

Runnable setups for the Nocleye API Gateway, each with a `gateway.yaml`, a small backend and a `docker-compose.yml` (or, for [hello-k8s](hello-k8s/), a Kubernetes manifest and the Helm chart). The step-by-step text of each one is in the [tutorials](https://nocleye.com/docs/tutorials/).

| Example | Tutorial | Gateway version |
|---|---|---|
| [hello-gateway](hello-gateway/) | [Put an API behind the gateway](https://nocleye.com/docs/tutorials/hello-gateway/) | v0.7.1-beta |
| [hello-k8s](hello-k8s/) | [Put an API behind the gateway on Kubernetes](https://nocleye.com/docs/tutorials/hello-k8s/) | v0.7.1-beta (chart 0.1.0) |
| [jwt-auth-basics](jwt-auth-basics/) | [Protect a route with a JWT](https://nocleye.com/docs/tutorials/jwt-auth-basics/) | v0.7.1-beta |
| [rate-limit-basics](rate-limit-basics/) | [Rate limits: global and route limits](https://nocleye.com/docs/tutorials/rate-limit-basics/) | v0.7.1-beta |
| [shared-rate-limit](shared-rate-limit/) | [Share a rate limit across gateways](https://nocleye.com/docs/tutorials/shared-rate-limit/) | v0.7.1-beta |
| [websocket-basics](websocket-basics/) | [Put a WebSocket behind the gateway](https://nocleye.com/docs/tutorials/websocket-basics/) | v0.7.1-beta |
| [grpc-basics](grpc-basics/) | [Put a gRPC service behind the gateway](https://nocleye.com/docs/tutorials/grpc-basics/) | v0.7.1-beta |

The backends shared by the examples are in [`apps`](apps/).

See the [documentation](https://nocleye.com/docs/) for the full reference.
