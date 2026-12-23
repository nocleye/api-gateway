<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/nocleye-hero-github-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/nocleye-hero-github-light.png">
    <img src="assets/nocleye-hero-github-light.png" alt="Nocleye: the control point for your API traffic">
  </picture>
</p>


<p align="center">
  <a href="https://nocleye.com">Website</a> ·
  <a href="https://nocleye.com/docs">Docs</a> ·
  <a href="https://nocleye.com/docs/releases/">Releases</a> ·
  <a href="https://hub.docker.com/r/nocleye/api-gateway">Docker Hub</a>
</p>

---

This repository is where we share what we ship: release notes, links to artifacts, helper utilities and examples.

## API Gateway

A self-hosted API gateway that sits in front of your backend services. One YAML file describes which service gets which request, who the caller is, how much they can call, and which headers get through.

- **Servers and routes:** map public paths to backends, rewrite paths, reach HTTPS backends with your own CA. Proxies gRPC and WebSocket next to REST.
- **Load balancing:** spread a server's traffic over the addresses of a DNS name or a fixed list, and skip endpoints that keep failing.
- **Header rules:** choose what is forwarded, removed or added.
- **Client identification:** identify callers by IP, bearer token, API key, custom header, custom query string or cookie.
- **Usage control:** rate limits per global, server or route scope, stackable, with burst control and an optional Redis-compatible shared store.
- **Authentication:** validate signed JWTs, OAuth2 tokens (JWKS or introspection) and encrypted JWE tokens, from a header or a cookie, and require scopes, before a request reaches your backend.
- **Browser security and sessions:** CORS answered by the gateway, CSRF protection on by default, and browser sessions issued and checked by the gateway.
- **Config check:** `nocleye check` validates your config and lists every error and warning before anything runs.
- **Observability:** JSON access log, Prometheus metrics, health probes, and a support server with a live config API.
- **Dashboard:** `nocleye gw-dashboard` shows what a gateway runs, edits and tries a new config, and promotes it to live without a restart.

Everything is defined once and bound by name, so the same rule can be reused anywhere in the config. Full details are in the [documentation](https://nocleye.com/docs/).

### Quick start

```bash
docker pull nocleye/api-gateway:v0.9.0-beta
# write gateway.yaml, then:
docker run --rm -v "$PWD/gateway.yaml:/etc/nocleye/gateway/gateway.yaml:ro" \
  -e GATEWAY_CONFIG_PATH=gateway.yaml nocleye/api-gateway:v0.9.0-beta check
```

The [Getting started guide](https://nocleye.com/docs/get-started/quickstart/) has a minimal config and the run command.

## Beta

**v0.9.0-beta is the last beta, and no more breaking changes are planned.** The config format is now `ApiVersion: v1`. Next come fixes, security and quality work, then the stable **1.0.0**.

Coming from an older version? The [release notes](releases/v0.9.0-beta.md) list what to change.

## Get it

Latest: **v0.9.0-beta** (2026-12-23)

| | |
|---|---|
| Downloads and verification | [nocleye.com/docs/releases](https://nocleye.com/docs/releases/) |
| Docker image | [`nocleye/api-gateway`](https://hub.docker.com/r/nocleye/api-gateway) |

## In this repository

- [`releases/`](releases/): release notes and links to artifacts.
- [`examples/`](examples/): the code of the [tutorials](https://nocleye.com/docs/tutorials/), with the sample backends they share in [`examples/apps/`](examples/apps/).
- [`lab/`](lab/): a local Kubernetes (k3d) lab: the gateway in front of two sample apps, with Prometheus, a Grafana dashboard and Locust traffic scenarios.
- Utilities for working with the binaries and images will be added here as they are ready.

## Feedback and support

Use GitHub issues for anything public:

- [Report a bug](https://github.com/nocleye/api-gateway/issues/new?template=bug_report.yml)
- [Request a feature](https://github.com/nocleye/api-gateway/issues/new?template=feature_request.yml)
- [Ask a question](https://github.com/nocleye/api-gateway/issues/new?template=question.yml)

**Security issues:** please do not open a public issue. Email **[contact@nocleye.com](mailto:contact@nocleye.com)** instead (see [SECURITY.md](.github/SECURITY.md)).

Want to fix or add an example, or improve the lab? See [CONTRIBUTING.md](CONTRIBUTING.md).

For anything else, or just to say hi, write to [contact@nocleye.com](mailto:contact@nocleye.com).

## License

Everything in this repository is under the [MIT license](LICENSE).

The gateway itself is not in this repository: its binaries and Docker image come with their own license, published with its third-party notices in [licenses](licenses). The Nocleye name and logo (`assets/logo.png`) are not covered by the MIT license.


Made by [Nocleye](https://nocleye.com)