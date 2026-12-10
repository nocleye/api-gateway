# Put an API behind the gateway on Kubernetes

The gateway installed with the Helm chart in front of httpbin: the config passed as a file, `helm test`, two routes with a path rewrite, the `404` for unknown paths, and the logs of each pod.

**Follow the tutorial: [Put an API behind the gateway on Kubernetes](https://nocleye.com/docs/tutorials/hello-k8s/)**

Chart version: `0.1.0`, gateway version: `v0.7.1-beta`

## Run it

Requires Docker, a Kubernetes 1.30+ cluster (the tutorial creates one with [k3d](https://k3d.io)), `kubectl`, Helm 3.8+, `curl`.

```sh
kubectl create namespace hello
kubectl -n hello apply -f httpbin.yaml
helm install gw oci://registry-1.docker.io/nocleye/api-gateway-chart --version 0.1.0 \
  --namespace hello --set-file config.content=gateway.yaml --wait
```

Send requests through `kubectl -n hello port-forward svc/gw-api-gateway 8080:80`, as the tutorial shows. Remove everything with `helm uninstall gw -n hello` and `kubectl delete namespace hello`.

## Files

| File | What it is |
|---|---|
| `gateway.yaml` | The gateway config |
| `httpbin.yaml` | The httpbin backend's Deployment and Service |
