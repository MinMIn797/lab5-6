# Лабораторная работа №5: Автоматизация сборки проекта

Консольное приложение на Python с декларативным управлением зависимостями через **Poetry** (`pyproject.toml`) и упаковкой в автономный исполняемый файл через **PyInstaller**.

## Требования
* Установленный **Python** версии `3.10` – `3.13`.

## Структура проекта
```text
lab5_project/
├── my_app/
│   ├── __init__.py
│   └── main.py
├── pyproject.toml
└── README.md
```

---

## Пошаговая инструкция (терминал)

### 1. Установка Poetry
Установите инструмент управления зависимостями (если он еще не установлен):
```bash
pip install poetry
```

### 2. Переход в папку проекта
Откройте терминал и перейдите в корневую папку с файлом `pyproject.toml`:
```bash
cd путь/к/папке/проекта
```

### 3. Установка зависимостей
Создайте виртуальное окружение и автоматически скачайте все библиотеки (`loguru`, `pydantic`, `pyinstaller`):
```bash
poetry install
```

### 4. Очистка старых сборок (фаза `clean`)
Перед новой сборкой удалите старые артефакты (папки `dist` и `build`):

* **Windows (PowerShell):**
  ```powershell
  Remove-Item -Recurse -Force dist, build -ErrorAction SilentlyContinue
  ```
* **Linux / macOS:**
  ```bash
  rm -rf dist build
  ```

### 5. Сборка проекта (фаза `build` / `package`)
Соберите стандартный дистрибутив Python (`.whl` и `.tar.gz`):
```bash
poetry build
```

Соберите автономный исполняемый файл со всеми зависимостями внутри:
```bash
poetry run python -m PyInstaller --onefile --name my_app my_app/main.py
```

### 6. Запуск готового приложения
Готовый файл появится в папке `dist`. Запустите его из терминала или откройте exe файл вручную:

* **Windows (PowerShell):**
  ```powershell
  .\dist\my_app.exe
  ```
* **Linux / macOS:**
  ```bash
  ./dist/my_app
  ```