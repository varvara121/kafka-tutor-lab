markdown
# Tutoring Platform Kafka Streaming

Лабораторная работа №1
Потоковая обработка данных с использованием Apache Kafka.

## Тема
Репетиторская платформа

Моделируются события проведенных занятий между репетиторами и учениками.

## Формат данных

```json
{
  "event_type": "lesson_completed",
  "tutor": "Александр Петров (математика)",
  "student": "Иван Петров (9 класс)",
  "subject": "Математика",
  "lesson_type": "Подготовка к ЕГЭ",
  "lesson_datetime": "2025-04-15 16:30:00",
  "duration_minutes": 90,
  "price": 2500,
  "rating": 4.8,
  "review": "Отличное занятие! Всё понятно объяснил",
  "payment_status": "paid",
  "timestamp": "2025-04-15T13:30:00.123Z"
}
```

Файлы проекта
producer.py — отправляет сообщения в Kafka

consumer.py — получает и проверяет сообщения

generator.py — генерирует случайные данные о занятиях

validator.py — проверяет корректность данных

requirements.txt — список зависимостей

Установка
bash
# Создать виртуальное окружение
python -m venv .venv

# Активировать (Windows)
.venv\Scripts\activate

# Установить зависимости
pip install -r requirements.txt
Запуск Kafka
bash
# Терминал 1 - ZooKeeper
cd C:\kafka
.\bin\windows\zookeeper-server-start.bat .\config\zookeeper.properties

# Терминал 2 - Kafka
cd C:\kafka
.\bin\windows\kafka-server-start.bat .\config\server.properties
Запуск приложения
bash
# Терминал 3 - Consumer
python consumer.py

# Терминал 4 - Producer
python producer.py
Валидация
Consumer проверяет:

наличие всех обязательных полей

корректный тип события (lesson_completed)

положительную цену (не больше 10000)

допустимую продолжительность (45, 60, 90 минут)

рейтинг в диапазоне 1.0-5.0

статус оплаты (paid или pending)

непустые имена репетитора, ученика и предмет

длину отзыва (не больше 500 символов)

Зависимости
text
kafka-python
text

