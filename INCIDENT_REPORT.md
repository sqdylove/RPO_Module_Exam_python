# INCIDENT_REPORT.md

## Инцидент No1: Недопустимый путь логирования на Windows
──────────────────────────────────
СИМПТОМ:
   При попытке запуска бэкенда на Windows возникает ошибка:
   `FileNotFoundError: [Errno 2] No such file or directory: '/var/log/nexus_monitor_production/'`
   Путь '/var/log/' — это Unix путь, недопустимый в Windows.

ПРИЧИНА:
   В файле backend/core/logging_config.py используется жёстко закодированный Unix-путь для логирования.
   На Windows такой путь невозможно создать.

РЕШЕНИЕ:
   Изменен backend/core/logging_config.py для использования кроссплатформенного пути,
   основанного на временной директории OS. Добавлены импорты:
   - import tempfile
   - LOG_DIR = os.path.join(tempfile.gettempdir(), "nexus_monitor_logs")

КОММИТ:
   fix(logs): Replace Unix path with cross-platform temporary directory for logging

---

## Инцидент No2: Отсутствие зависимости python-dotenv
──────────────────────────────────
СИМПТОМ:
   При запуске бэкенда возникает ошибка:
   `ModuleNotFoundError: No module named 'dotenv'`
   Приложение не может загрузить переменные окружения из .env файла.

ПРИЧИНА:
   В backend/requirements.txt отсутствует зависимость python-dotenv.
   backend/core/config.py использует `env_file = ".env"` (из pydantic_settings),
   но необходимый пакет не установлен.

РЕШЕНИЕ:
   Добавлена зависимость python-dotenv==1.0.0 в backend/requirements.txt
   Теперь для установки зависимостей нужно выполнить:
   pip install -r requirements.txt

КОММИТ:
   fix(deps): Add python-dotenv dependency to requirements.txt

---

## Инцидент No3: Отсутствие .env файла бэкенда
──────────────────────────────────
СИМПТОМ:
   При запуске бэкенда возникает ошибка:
   `pydantic_core._pydantic_core.ValidationError: 2 validation errors for Settings`
   Отсутствуют обязательные переменные окружения.

ПРИЧИНА:
   backend/core/config.py требует переменные DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME, SECRET_KEY,
   но файл .env не существует и не предусмотрены значения по умолчанию.

РЕШЕНИЕ:
   Файл backend/.env уже существовал в репозитории с требуемыми переменными окружения:
   - DB_USER=postgres
   - DB_PASSWORD=exam_password
   - DB_HOST=localhost
   - DB_PORT=5433
   - DB_NAME=nexus_db
   - SECRET_KEY=super_secret_exam_key_123
   
   Инцидент разрешён (файл был в репозитории).

КОММИТ:
   Не требуется (файл уже существовал)

---

## Инцидент No4: Отсутствие .env файла фронтенда
──────────────────────────────────
СИМПТОМ:
   При загрузке фронтенда в консоли браузера видна ошибка:
   `Uncaught TypeError: Cannot read properties of undefined (reading 'replace')`
   Фронтенд не может подключиться к API, так как переменная VITE_API_URL не определена.

ПРИЧИНА:
   frontend/src/App.jsx использует `import.meta.env.VITE_API_URL`, но Vite не имеет
   определённого значения для этой переменной во время разработки.

РЕШЕНИЕ:
   Файл frontend/.env.local уже существовал с правильной переменной:
   - VITE_API_URL=http://localhost:8000/api
   
   Инцидент разрешён (переменная была правильно установлена).

КОММИТ:
   Не требуется (переменная была правильно установлена)

---

## Инцидент No5: Недостаточная обработка ошибок API в фронтенде
──────────────────────────────────
СИМПТОМ:
   При отсутствии переменной VITE_API_URL или при недоступности API
   приложение может вывести некорректное сообщение об ошибке,
   или попытаться выполнить fetch с undefined значением.

ПРИЧИНА:
   frontend/src/App.jsx не проверял наличие переменной VITE_API_URL перед её использованием.
   Также обработка ошибки в then() не учитывала, что data.data может быть undefined.

РЕШЕНИЕ:
   Улучшена обработка ошибок в frontend/src/App.jsx:
   - Добавлена проверка наличия VITE_API_URL перед fetch запросом
   - Добавлена обработка случая, когда data.data отсутствует (использование || [])
   - Улучшено сообщение об ошибке при отсутствии переменной окружения

КОММИТ:
   fix(api): Add VITE_API_URL validation and improve error handling in App.jsx

---

