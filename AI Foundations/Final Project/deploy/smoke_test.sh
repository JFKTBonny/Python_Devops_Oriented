#!/usr/bin/env bash
# Checks the deployed service end to end: a real prediction, then Prometheus
# scraping both pods and recording it. Uses the current kubectl context.
set -euo pipefail

ns=ticket-triage
kubectl -n "$ns" rollout status deployment/ticket-triage --timeout=120s
kubectl -n "$ns" rollout status deployment/prometheus --timeout=120s

kubectl -n "$ns" port-forward service/ticket-triage 18000:80 >/dev/null &
api=$!
kubectl -n "$ns" port-forward service/prometheus 19090:9090 >/dev/null &
prom=$!
trap 'kill $api $prom 2>/dev/null || true' EXIT

retry="--silent --show-error --fail --retry 10 --retry-delay 1 --retry-connrefused"
result=$(curl $retry -H 'Content-Type: application/json' \
  -d '{"text": "I was charged twice for my monthly subscription"}' \
  http://localhost:18000/triage)
echo "Prediction: $result"
grep -q '"category":"billing"' <<<"$result"

query() {
  curl $retry --get --data-urlencode "query=$1" http://localhost:19090/api/v1/query
}
for _ in $(seq 30); do
  up=$(query 'sum(up{job="ticket-triage"})')
  predictions=$(query 'sum(triage_predictions_total)')
  if grep -q '"2"\]' <<<"$up" && grep -qE '"[1-9][0-9]*"\]' <<<"$predictions"; then
    echo "Prometheus scrapes both pods and recorded the prediction."
    exit 0
  fi
  sleep 2
done
echo "Prometheus did not report the expected metrics." >&2
echo "$up" "$predictions" >&2
exit 1
