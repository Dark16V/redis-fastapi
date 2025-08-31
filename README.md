# A minimal example of using Redis for data caching to improve performance and reduce database load

To use it, follow these steps

1. First, clone the repository:
```bash
git clone https://github.com/Dark16V/redis-fastapi.git
```
2. Navigate to the project directory.
```bash
cd ./redis-fastapi
```
3. Create a Docker Compose image
```bash
docker-compose build  
```
4. Run it
```bash
docker-compose up -d
```
5. Go to **[http://localhost:8000/docs](http://localhost:8000/docs)** and test the endpoints. On the first request, the data is fetched from the database, so the execution time will be about 0.1 seconds. On the second request, however, the data is retrieved from the cache (Redis), and the execution will be significantly faster.
6. To stop docker, enter `docker-compose down` in the terminal:
```bash
docker-compose down
```
