# CI/CD и наблюдаемость
helm upgrade --install demo ./helm-chart  -n app-helm --create-namespace
helm install monitoring oci://ghcr.io/prometheus-community/charts/kube-prometheus-stack -n monitoring --create-namespace
kubectl get secret -n monitoring monitoring-grafana -o jsonpath="{.data.admin-password}" | base64 --decode ; echo
## Порядок развертки приложения
1. Подготовить kubernrtes кластер в minikube, перевести kubectl в контекст minikube:
```
kubectl config use-context minikube
```
2. Установить traefik в качестве ingress:
```
helm repo add traefik https://traefik.github.io/charts
helm repo update
helm upgrade --install traefik traefik/traefik -n traefik --create-namespace -f traefik-values.yaml --wait
```
3. Развернуть мониторинг на кластере:
```
helm install monitoring oci://ghcr.io/prometheus-community/charts/kube-prometheus-stack -n monitoring --create-namespace
```
3. Применить Helm чарт:
```
helm upgrade --install demo ./helm-chart  -n app-helm --create-namespace
```
4. Запустить туннель из minikube
```
minikube tunnel
```
5. Проверить запуск на 80 порту
6. Зайти в интерфейс Grafana на 3000 проту получить пароль для входа, вызвав
```
kubectl get secret -n monitoring monitoring-grafana -o jsonpath="{.data.admin-password}" | base64 --decode ; echo
```