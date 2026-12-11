# Kubernetes manifest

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
3. Создать namespace и применить конфигурацию:
```
kubectl create namespace app-namespace
minikube kubectl -- apply -f . -n app-namespace
```
3. Через Helm:
```
helm upgrade --install demo ./helm-chart  -n app-helm --create-namespace --wait
```
4. Запустить туннель из minikube
```
minikube tunnel
```
5. Проверить запуск на 80 порту локалхоста