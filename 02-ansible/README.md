# Ansible playbook

## Порядок билда и залива образа на DockerHub
1. Установить ansible-galaxy collection install community.docker
2. Изменить адрес хоста в inventory.ini на актуальный
3. Запустить плэйбук: ansible-playbook -i inventory.ini playbook.yml -u ubuntu
4. Проверить доступ на 80 порту хоста

## Обоснование алгоритма балансировки

Для балансировки выбран round robin - соединения короткие, дсотаточно кругового распределения без траты ресурсов на оптимизацию нагрузки.