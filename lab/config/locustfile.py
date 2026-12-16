"""Locust scenarios for the lab, run by traffic.sh as a Job.

One User class per scenario. Routes mirror config/gateway.yaml
(svc-a = go-httpbin, svc-b = podinfo). JWT keys come from the gw-jwt Secret.
"""
import os
import random
import string
import time
from pathlib import Path

import jwt
from locust import FastHttpUser, between, task

KEYS = Path("/jwt")


def rand(k: int) -> str:
    return "".join(random.choices(string.ascii_letters + string.digits, k=k))


def token(alg: str, key_file: str, sub: str) -> str:
    now = int(time.time())
    key = (KEYS / key_file).read_bytes().strip()
    return jwt.encode({"sub": sub, "iat": now, "exp": now + 3600}, key, algorithm=alg)


class ClientUser(FastHttpUser):
    """Each user is its own client (X-Forwarded-For, trusted by the gateway),
    so the per-IP limits count users apart, not the whole Locust pod."""
    abstract = True

    def on_start(self):
        # 198.18.0.0/15, the benchmarking range
        self.ip = f"198.{random.randint(18, 19)}.{random.randint(0, 255)}.{random.randint(1, 254)}"

    def get(self, path, ok=(), **kw):
        """ok: status codes that count as success in the summary (True: any)."""
        kw.setdefault("headers", {})["X-Forwarded-For"] = self.ip
        with self.client.get(path, catch_response=True, **kw) as r:
            if ok is True or r.status_code in ok:
                r.success()


class SteadyUser(ClientUser):
    """Plain passthrough: fast and slow 2xx on both upstreams."""
    wait_time = between(0.5, 1.5)

    @task(4)
    def httpbin(self):
        self.get("/a/open/get")

    @task(2)
    def podinfo(self):
        # svc-b allows 50/min per IP: users that drew the same IP can hit it
        self.get(random.choice(["/b/open/", "/b/open/version"]), name="/b/open/*", ok=(429,))

    @task(2)
    def delay(self):
        self.get(f"/a/open/delay/{random.choice(['50ms', '800ms'])}", name="/a/open/delay/*")

    @task(1)
    def headers(self):
        self.get("/a/open/headers")


class ErrorsUser(ClientUser):
    """4xx/5xx from the upstream, flaky responses and 502 from a dead server."""
    wait_time = between(0.5, 1.5)

    @task(2)
    def status(self):
        self.get(f"/a/open/status/{random.choice([400, 404, 500, 503])}", name="/a/open/status/*", ok=True)

    @task(2)
    def unstable(self):
        self.get("/a/open/unstable?failure_rate=0.3", name="/a/open/unstable", ok=True)

    @task(1)
    def down(self):
        self.get("/down/x", ok=True)


class RateLimitUser(ClientUser):
    """Route/server limits and a lifetime quota; 3 noisy clients send half the traffic."""
    wait_time = between(0.1, 0.5)
    clients = [f"client-{i}" for i in range(30)]

    def client_id(self) -> dict:
        return {"X-Client-Id": random.choice(self.clients[:3] * 10 + self.clients)}

    @task
    def limited(self):
        self.get("/a/limited/get", headers=self.client_id(), ok=(429,))

    @task
    def server_and_route_limited(self):
        self.get("/b/limited/version", ok=(429,))

    @task
    def quota(self):
        self.get("/a/quota/get", headers=self.client_id(), ok=(429,))


class AuthUser(ClientUser):
    """Valid HS256/HS512 tokens, missing tokens and garbage tokens."""
    wait_time = between(0.5, 1.5)

    def on_start(self):
        super().on_start()
        # the caller on auth routes is the token's sub: one per user, like the IP
        sub = f"lab-user-{rand(8)}"
        self.hs256 = token("HS256", "hs256.key", sub)
        self.hs512 = token("HS512", "hs512.key", sub)

    @task(4)
    def valid(self):
        self.get("/a/secure/get", headers={"Authorization": f"Bearer {self.hs256}"})
        self.get("/b/secure/version", headers={"X-Auth-Token": self.hs512})

    @task(3)
    def missing(self):
        self.get("/a/secure/get", name="/a/secure/get (no token)", ok=(401,))

    @task(3)
    def garbage(self):
        self.get("/a/secure/get", name="/a/secure/get (bad token)", ok=(401,),
                 headers={"Authorization": "Bearer garbage.garbage.garbage"})


class ScannerUser(ClientUser):
    """Probes for well-known paths, all unmatched."""
    wait_time = between(0.2, 1)
    guesses = ["/wp-admin", "/.env", "/.git/config", "/admin", "/phpmyadmin"]

    @task
    def probe(self):
        self.get(random.choice(self.guesses + ["/" + rand(8).lower()]), name="scanner", ok=True)


# LOCUST_WEIGHTS="SteadyUser=110,AuthUser=9" (traffic.sh -w): users are split
# between classes in proportion to their weight, default 1.
for item in filter(None, os.environ.get("LOCUST_WEIGHTS", "").split(",")):
    name, _, weight = item.partition("=")
    globals()[name.strip()].weight = int(weight)
