# Web приложение

## Порядок билда и залива образа на DockerHub
1. Перейти в директорию с Dockerfile
2. Сбилдить образ: "docker build --platform linux/amd64,linux/arm64 -t barsymey/appimage:1.0.0 ."
3. Залогиниться на DockerHub: "docker login"
4. Запушить образ: "docker image push barsymey/appimage:1.0.0"