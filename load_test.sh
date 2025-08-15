# load_test.sh
#!/bin/bash

# Запуск сервера в фоновом режиме
python -m http_server.server &
SERVER_PID=$!
sleep 1  # Даем серверу время на запуск

# Тестирование с Apache Benchmark (ab)
echo "Running load test with ab..."
ab -n 1000 -c 100 http://localhost:8080/

# Альтернатива с wrk (если установлен)
if command -v wrk &> /dev/null; then
    echo -e "\nRunning load test with wrk..."
    wrk -t4 -c100 -d10s http://localhost:8080/
fi

# Остановка сервера
kill $SERVER_PID