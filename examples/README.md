# Examples

Runnable setups for the Nocleye API Gateway, each with a `gateway.yaml`, a small backend and a `docker-compose.yml`. The step-by-step text of each one is in the [tutorials](https://nocleye.com/docs/tutorials/).

| Example | Tutorial | Gateway version |
|---|---|---|
| [hello-gateway](hello-gateway/) | [Put an API behind the gateway](https://nocleye.com/docs/tutorials/hello-gateway/) | v0.7.0-beta |
| [jwt-auth-basics](jwt-auth-basics/) | [Protect a route with a JWT](https://nocleye.com/docs/tutorials/jwt-auth-basics/) | v0.7.0-beta |
| [rate-limit-basics](rate-limit-basics/) | [Rate limits: global and route limits](https://nocleye.com/docs/tutorials/rate-limit-basics/) | v0.7.0-beta |
| [shared-rate-limit](shared-rate-limit/) | [Share a rate limit across gateways](https://nocleye.com/docs/tutorials/shared-rate-limit/) | v0.7.0-beta |

The backends shared by the examples are in [`apps`](apps/).

See the [documentation](https://nocleye.com/docs/) for the full reference.
