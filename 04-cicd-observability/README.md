# CI/CD и наблюдаемость
helm upgrade --install demo ./helm-chart  -n app-helm --create-namespace
helm install monitoring oci://ghcr.io/prometheus-community/charts/kube-prometheus-stack -n monitoring --create-namespace
kubectl get secret -n monitoring monitoring-grafana -o jsonpath="{.data.admin-password}" | base64 --decode ; echo
## Предусловия

Рекомендуемая среда для развертывания приложения состоит из:
1. ОС - ubuntu 26.04
2. Minikube в качестве тестового кластера
3. Kubectl с активным контекстом Minikube
4. Helm
5. Мониторинг на kube-prometheus-stack
6. Ингресс на traefik
7. prometheus-blackbox-exporter для сбора проб с приложения

Настроить среду на виртуальной машине с доступом по ssh можно при помощи Ansible плэйбука в папке ./bootstrap
HOST_ADDRESS в inventory.txt заменить на адрес ВМ

## Порядок развертки приложения

1. Скопировать на кластер чарт и конфиги:
```
scp -r ./helm-chart user@host:helm-chart
```
2. На хосте применить Helm чарт:
```
helm upgrade --install app-helm ./helm-chart  -n app-helm --create-namespace
```
3. Применить конфигурации traefik и blackbox
```
helm upgrade --install traefik traefik/traefik -n traefik --create-namespace -f ~/app-chart/traefik-values.yaml
helm upgrade --install blackbox oci://ghcr.io/prometheus-community/charts/prometheus-blackbox-exporter -n monitoring --create-namespace -f ~/app-chart/blackbox-values.yaml
```
4. Запустить туннель из minikube
```
minikube tunnel
```
5. Проверить запуск на 80 порту
6. Зайти в интерфейс Grafana на 3000 проту. Получить пароль для входа, вызвав
```
kubectl get secret -n monitoring monitoring-grafana -o jsonpath="{.data.admin-password}" | base64 --decode ; echo
```
Войти, используя полученный пароль под именем admin

## Автоматизация через GitHub Actions

Воркфлоу в папке .github/workflows выполняет сборку и залив образа на DockerHub, валидацию чарта и деплой приложения.
Триггером является пуш в главную ветку репозитория.

Для корректной работы в репозитории нужно прописать следуюшие секреты:

### GitHub Secrets:

DOCKER_PAT          - токен доступа с DockerHub
DOCKER_USER         - пользователь DockerHub
IMAGE_NAME          - имя образа на DockerHub
SSH_HOST            - адрес хоста с доступом к кластеру
SSH_PRIVATE_KEY     - ключ доступа к хосту
SSH_USER            - пользователь хоста

### Скрин с прогона

![Скрин с прогона](./img/schegithub-actions-screenshotme.png)

## Мониторинг

[Дэшборд Grafana с золотыми метриками](.dashboards/app-golden-signals.json)