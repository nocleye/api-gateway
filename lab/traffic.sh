#!/usr/bin/env bash
# Runs Locust (config/locustfile.py) in the cluster against the gateway and
# prints its summary when done.
#
#   ./traffic.sh [-u users] [-r spawn-rate] [-t duration] [-w Class=weight ...] [-W workers] [UserClass ...]
#
# Classes: SteadyUser ErrorsUser RateLimitUser AuthUser ScannerUser (default: all, weight 1)
# -W N: one master and N worker pods, for more than ~1-2k req/s (one user ~1 req/s).
# Examples:
#   ./traffic.sh -t 2m
#   ./traffic.sh -u 300 -r 100 -t 30s SteadyUser     # spike
#   ./traffic.sh -u 105 -r 10 -t 30m -w SteadyUser=30 -w AuthUser=2   # busy, few errors
#   ./traffic.sh -u 5800 -r 200 -t 30m -W 8 -w SteadyUser=110 -w AuthUser=9   # ~5.5k req/s, ~10% auth, ~9% errors
set -euo pipefail

CLUSTER="${CLUSTER:-nocleye-obs}"
LOCUST_IMAGE="${LOCUST_IMAGE:-locustio/locust:2.47.0}"
PYJWT_VERSION="${PYJWT_VERSION:-2.15.1}"
USERS=20 RATE=5 DURATION=60s WEIGHTS= WORKERS=0

usage() { sed -n '2,13p' "$0" | sed 's/^# \{0,1\}//'; exit "${1:-0}"; }
while getopts "u:r:t:w:W:h" opt; do
  case "$opt" in
    u) USERS="$OPTARG" ;;
    r) RATE="$OPTARG" ;;
    t) DURATION="$OPTARG" ;;
    w) WEIGHTS="${WEIGHTS:+$WEIGHTS,}$OPTARG" ;;
    W) WORKERS="$OPTARG" ;;
    h) usage ;;
    *) usage 1 ;;
  esac
done
shift $((OPTIND - 1))
CLASSES=("$@")
[[ ${#CLASSES[@]} -eq 0 ]] && CLASSES=(SteadyUser ErrorsUser RateLimitUser AuthUser ScannerUser)

KC=(kubectl --context "k3d-$CLUSTER" -n nocleye-obs)
"${KC[@]}" delete job/traffic job/traffic-workers service/traffic-master --ignore-not-found --wait=true >/dev/null

# job NAME ROLE PODS LOCUST-ARGS
job() {
  cat <<YAML
apiVersion: batch/v1
kind: Job
metadata:
  name: $1
spec:
  backoffLimit: 0
  completions: $3
  parallelism: $3
  ttlSecondsAfterFinished: 3600
  template:
    metadata:
      labels: {app: traffic, role: $2}
    spec:
      restartPolicy: Never
      containers:
        - name: locust
          image: ${LOCUST_IMAGE}
          env:
            - {name: LOCUST_WEIGHTS, value: "${WEIGHTS}"}
          command: [sh, -c]
          args:
            - >-
              pip install -q --disable-pip-version-check --target /tmp/py pyjwt==${PYJWT_VERSION} &&
              PYTHONPATH=/tmp/py exec locust -f /locust/locustfile.py $4 ${CLASSES[*]}
          volumeMounts:
            - {name: locustfile, mountPath: /locust, readOnly: true}
            - {name: jwt, mountPath: /jwt, readOnly: true}
      volumes:
        - name: locustfile
          configMap: {name: locustfile}
        - name: jwt
          secret: {secretName: gw-jwt}
YAML
}

RUN="--headless --host http://gateway:8080 -u ${USERS} -r ${RATE} -t ${DURATION} --only-summary --exit-code-on-error 0"
echo "locust: ${USERS} users, spawn ${RATE}/s, ${DURATION}, ${WORKERS} workers, classes: ${CLASSES[*]}${WEIGHTS:+, weights: $WEIGHTS}"
if [[ "$WORKERS" -eq 0 ]]; then
  job traffic single 1 "$RUN" | "${KC[@]}" apply -f - >/dev/null
else
  # The master runs the test and prints the summary; workers find it through a
  # headless Service and start once it is Ready.
  {
    cat <<YAML
apiVersion: v1
kind: Service
metadata:
  name: traffic-master
spec:
  clusterIP: None
  selector: {app: traffic, role: master}
  ports:
    - {name: locust, port: 5557}
---
YAML
    job traffic master 1 "--master --expect-workers ${WORKERS} ${RUN}"
  } | "${KC[@]}" apply -f - >/dev/null
  "${KC[@]}" wait pod -l job-name=traffic --for=condition=Ready --timeout=180s >/dev/null
  job traffic-workers worker "$WORKERS" "--worker --master-host traffic-master" | "${KC[@]}" apply -f - >/dev/null
fi

"${KC[@]}" wait pod -l job-name=traffic --for=condition=Ready --timeout=120s >/dev/null 2>&1 \
  || "${KC[@]}" wait pod -l job-name=traffic --for=jsonpath='{.status.phase}'=Succeeded --timeout=5s >/dev/null 2>&1 || true
# With many pods, following logs can fail (kubelet "too many open files"):
# then wait for the Job and print them.
if ! "${KC[@]}" logs -f job/traffic; then
  "${KC[@]}" wait job/traffic --for=condition=Complete --timeout=24h >/dev/null 2>&1 || true
  "${KC[@]}" logs job/traffic
fi
