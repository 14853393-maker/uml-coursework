# Docker Coursework

## Інструменти
Docker Desktop/Engine, Docker Compose, Python 3, Flask, PostgreSQL, Redis, Nginx, PlantUML.

## Структура
- `app.py`, `Dockerfile` — окреме Python-завдання.
- `app/` — Flask backend і його Dockerfile.
- `frontend/` — HTML frontend.
- `site/` — власна сторінка для Nginx volume.
- `docker-compose.yml` — чотири сервіси: frontend, backend, db, redis.
- `diagrams/architecture.puml` — UML-діаграма компонентів.

## 1. Встановлення
Windows: встановіть Docker Desktop з https://www.docker.com/products/docker-desktop/ і запустіть його. Дочекайтеся `Engine running`.
У PowerShell:
```powershell
docker --version
docker compose version
```

## 2. Hello World та список контейнерів
```powershell
docker run hello-world
docker ps -a
```
Видаліть контейнер за його фактичним ID зі стовпця CONTAINER ID:
```powershell
docker rm CONTAINER_ID
docker rmi hello-world
```

## 3. Nginx
```powershell
docker run -d --name nginx-demo -p 8080:80 nginx
```
Перейдіть на http://localhost:8080. Потім:
```powershell
docker stop nginx-demo
docker rm nginx-demo
```

## 4. Власна HTML-сторінка через volume
У PowerShell з кореневої папки проєкту:
```powershell
docker run -d --name nginx-custom -p 8080:80 -v "${PWD}/site:/usr/share/nginx/html" nginx
```
Перейдіть на http://localhost:8080. Для завершення:
```powershell
docker stop nginx-custom
docker rm nginx-custom
```
Якщо порт зайнятий, замініть `8080:80` на `8081:80` і відкрийте localhost:8081.

## 5. Python image
У кореневій папці:
```powershell
docker build -t my-python-app .
docker run --rm my-python-app
```
Очікуваний вивід: `Hello, Docker!`

## 6. Чотири сервіси
У кореневій папці:
```powershell
docker compose up --build
```
Або у фоні:
```powershell
docker compose up --build -d
docker compose ps
docker compose logs
```
Перевірте:
- Frontend: http://localhost:8080
- Backend: http://localhost:5000/health
- Backend + перевірка DB/Redis: http://localhost:5000/

Зупинка:
```powershell
docker compose down
```
Видалення разом із даними PostgreSQL:
```powershell
docker compose down -v
```
Увага: `-v` видаляє дані бази.

## 7. Архітектура
- Frontend — Nginx + HTML, host port 8080.
- Backend — Python + Flask, host port 5000.
- Database — PostgreSQL, TCP 5432 усередині мережі Compose.
- Cache — Redis, TCP 6379 усередині мережі Compose.
- Frontend → Backend: HTTP/JSON.
- Backend → PostgreSQL: TCP/SQL.
- Backend → Redis: TCP/Redis protocol.

## 8. Скриншоти для звіту
Зробіть власні скриншоти виконання:
1. Docker Desktop `Engine running`.
2. `docker run hello-world`.
3. `docker ps -a`.
4. `docker rm` і `docker rmi`.
5. Nginx у браузері на localhost:8080.
6. Власна HTML-сторінка після volume.
7. `docker build` і `docker run` з `Hello, Docker!`.
8. `docker compose up --build` або `docker compose ps` із чотирма сервісами.
9. Frontend та Backend у браузері.
10. UML preview діаграми.

## 9. GitHub
Створіть репозиторій `docker-coursework` і завантажте всі файли цієї папки. Додайте власні скриншоти в `screenshots/`. Не завантажуйте `.env` із реальними паролями.
