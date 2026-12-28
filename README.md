
<p align="center">
  <img src="assets/banner.webp" width="100%" alt="Webhook Studio">
</p>

<h1 align="center">Webhook Studio 7.0</h1>

<p align="center">
  Создавай. Настраивай. Отправляй.
  <br>
  Современный редактор вебхуков Discord.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-7.0-FFD500?style=for-the-badge">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge">
  <img src="https://img.shields.io/badge/macOS-Supported-black?style=for-the-badge&logo=apple">
  <img src="https://img.shields.io/badge/Windows-Supported-0078D4?style=for-the-badge">
  <img src="https://img.shields.io/badge/Open%20Source-Free-85E6B1?style=for-the-badge">
</p>

---

## 📖 О проекте

**Webhook Studio** — бесплатный редактор вебхуков Discord с открытым исходным кодом, современным дизайном и удобным интерфейсом.

Создавайте красивые сообщения, настраивайте Embed-блоки, добавляйте изображения и кнопки, просматривайте результат в реальном времени и отправляйте сообщения непосредственно в Discord.

Для использования программы не требуется создавать собственного Discord-бота.

## ✨ Возможности

- Предпросмотр сообщений в реальном времени.
- Создание и редактирование Embed-блоков.
- Форматирование текста.
- Загрузка изображений с компьютера.
- Добавление кнопок со ссылками.
- Получение названия и аватарки вебхука.
- Экспорт и импорт JSON-пресетов.
- Светлая и тёмная темы.
- Русский и английский языки.
- Плавные анимации интерфейса.
- Приветственный экран.
- Встроенное обучение.
- Поддержка macOS и Windows.
- Локальная работа приложения.
- Бесплатное использование.

---

## 📸 Интерфейс

### Приветственный экран

![Приветственный экран](assets/welcome.webp)

### Редактор сообщений

![Редактор](assets/editor.webp)

### Экран запуска

![Запуск](assets/startup.webp)

---

## 📥 Скачать

<p align="center">
  <a href="https://github.com/stasspasjuk-rgb/Webhook-studio/releases/latest">
    <img src="https://img.shields.io/badge/Скачать-macOS-000000?style=for-the-badge&logo=apple&logoColor=white">
  </a>
  <a href="https://github.com/stasspasjuk-rgb/Webhook-studio/releases/latest">
    <img src="https://img.shields.io/badge/Скачать-Windows-0078D4?style=for-the-badge">
  </a>
</p>

Все версии программы доступны в разделе [Releases](https://github.com/stasspasjuk-rgb/Webhook-studio/releases).

Также в конце этой страницы доступна установка одной командой.

---

## 🍎 Установка на macOS

### 1. Установите Python

Скачайте Python 3 с официального сайта:

https://www.python.org/downloads/

Если Python уже установлен, пропустите этот шаг.

Для проверки откройте Терминал и выполните:

```bash
python3 --version
```

### 2. Скачайте лаунчер

Перейдите в раздел Releases и скачайте:

`Webhook-Studio-7-Mac.command`

Поместите файл в папку «Загрузки».

### 3. Запустите программу

Нажмите Command + Space, введите Terminal и нажмите Enter.

Выполните:

```bash
chmod +x ~/Downloads/Webhook-Studio-7-Mac.command
```

Затем:

```bash
bash ~/Downloads/Webhook-Studio-7-Mac.command
```

Дождитесь установки необходимых зависимостей.

После запуска приложение должно открыться в браузере.

Не закрывайте Терминал во время работы программы.

---

## 🪟 Установка на Windows

### 1. Установите Python

Скачайте Python 3:

https://www.python.org/downloads/

При установке обязательно отметьте:

**Add Python to PATH**

Затем нажмите Install Now.

### 2. Скачайте лаунчер

Перейдите в раздел Releases и скачайте:

`Webhook-Studio-7-Windows.bat`

### 3. Запустите программу

Дважды нажмите на скачанный файл.

Лаунчер предназначен для автоматической установки зависимостей и запуска приложения.

При первом запуске установка может занять несколько минут.

Не закрывайте командную строку во время работы программы.

---

## 🚀 Как пользоваться

### Создание вебхука

1. Откройте Discord.
2. Перейдите в настройки своего сервера.
3. Откройте раздел «Интеграции».
4. Выберите «Вебхуки».
5. Создайте новый вебхук.
6. Выберите нужный канал.
7. Скопируйте URL вебхука.

### Отправка сообщения

1. Запустите Webhook Studio.
2. Вставьте URL вебхука.
3. Напишите текст сообщения.
4. Настройте Embed-блоки.
5. Добавьте изображения или кнопки.
6. Проверьте предпросмотр.
7. Нажмите кнопку отправки.

Сообщение появится в выбранном канале Discord.

## 💾 JSON-пресеты

Сохраняйте созданные сообщения и используйте их повторно.

Для сохранения сообщения используйте экспорт JSON.

Для восстановления сообщения импортируйте ранее сохранённый JSON-файл.

Перед публикацией пресета убедитесь, что он не содержит секретных данных.

## 🎨 Персонализация

Доступные темы:

- ☀️ Светлая.
- 🌙 Тёмная.

Доступные языки:

- 🇷🇺 Русский.
- 🇬🇧 English.

---

## 💻 Системные требования

- macOS или Windows.
- Python 3.
- Современный браузер.
- Подключение к интернету.
- URL вебхука Discord.

## ⚙️ Используемые технологии

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- JSON
- Discord Webhook API

## 📁 Структура проекта

```text
Webhook-studio/
├── assets/
│   ├── logo.webp
│   ├── banner.webp
│   ├── welcome.webp
│   ├── editor.webp
│   └── startup.webp
├── templates/
│   └── index.html
├── app.py
├── requirements.txt
├── LICENSE
├── .gitignore
└── README.md
```

---

## 🛠 Ручная установка

Скачайте исходный код через Code → Download ZIP или клонируйте репозиторий:

```bash
git clone https://github.com/stasspasjuk-rgb/Webhook-studio.git
cd Webhook-studio
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m flask --app app run --port 5000
```

### Windows (CMD)

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m flask --app app run --port 5000
```

После запуска откройте в браузере:

http://127.0.0.1:5000

---

## ❓ Решение проблем

### Программа не открывается

Убедитесь, что Python установлен, а окно Терминала или командной строки не закрыто.

### Windows не находит Python

Переустановите Python, отметив Add Python to PATH.

### macOS не разрешает открыть лаунчер

Запустите скачанный файл через Терминал, как указано в инструкции выше.

### Браузер не открылся автоматически

Откройте вручную:

http://127.0.0.1:5000

### Порт 5000 занят

При ручном запуске используйте другой порт:

```bash
python -m flask --app app run --port 8080
```

Затем откройте:

http://127.0.0.1:8080

### Как остановить программу?

Нажмите Ctrl + C в окне Терминала или командной строки.

---

## 🔒 Безопасность

Никогда не передавайте URL своего вебхука посторонним людям.

Любой человек, получивший этот URL, может отправлять сообщения от имени вашего вебхука.

Если URL был опубликован случайно, удалите вебхук в настройках Discord и создайте новый.

## 🐛 Обратная связь

Нашли ошибку или хотите предложить новую функцию?

Создайте обращение в разделе:

[GitHub Issues](https://github.com/stasspasjuk-rgb/Webhook-studio/issues)

## 📄 Лицензия

Условия использования и распространения проекта указаны в файле [LICENSE](LICENSE).

## 👨‍💻 Разработчик

**Oxolo**

GitHub: [stasspasjuk-rgb](https://github.com/stasspasjuk-rgb)

Если вам понравился проект, поставьте ⭐ репозиторию!

---

## ⚡ Быстрая установка одной командой

Не хотите скачивать файлы вручную?

Просто установите Python 3 и выполните команду для своей операционной системы.

Команда автоматически:

- Скачает актуальные исходники с GitHub.
- Распакует файлы.
- Создаст виртуальное окружение Python.
- Установит необходимые зависимости.
- Запустит локальный сервер.
- Откроет Webhook Studio в браузере.

### 🍎 macOS — Terminal

Откройте Терминал и вставьте команду целиком:

```bash
mkdir -p "$HOME/WebhookStudio" && cd "$HOME/WebhookStudio" && curl -fL https://github.com/stasspasjuk-rgb/Webhook-studio/archive/refs/heads/main.zip -o source.zip && unzip -o source.zip && cd Webhook-studio-main && python3 -m venv .venv && .venv/bin/python -m pip install -r requirements.txt && (sleep 3; open http://127.0.0.1:5000) & 
```

Для запуска сервера после установки выполните:

```bash
cd "$HOME/WebhookStudio/Webhook-studio-main" && .venv/bin/python -m flask --app app run --port 5000
```

Или используйте полноценную команду установки и запуска:

```bash
mkdir -p "$HOME/WebhookStudio" && cd "$HOME/WebhookStudio" && curl -fL https://github.com/stasspasjuk-rgb/Webhook-studio/archive/refs/heads/main.zip -o source.zip && unzip -o source.zip && cd Webhook-studio-main && python3 -m venv .venv && .venv/bin/python -m pip install -r requirements.txt && { (sleep 3; open http://127.0.0.1:5000) & .venv/bin/python -m flask --app app run --port 5000; }
```

### 🪟 Windows — PowerShell

Нажмите Win + R, введите `powershell` и нажмите Enter.

Вставьте команду целиком:

```powershell
$ErrorActionPreference='Stop'; $dir="$env:USERPROFILE\WebhookStudio"; New-Item -ItemType Directory -Force -Path $dir | Out-Null; Set-Location $dir; Invoke-WebRequest -Uri "https://github.com/stasspasjuk-rgb/Webhook-studio/archive/refs/heads/main.zip" -OutFile "source.zip"; Expand-Archive -Path "source.zip" -DestinationPath "." -Force; Set-Location "Webhook-studio-main"; py -m venv .venv; if ($LASTEXITCODE -ne 0) { throw "Python error" }; & ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt; if ($LASTEXITCODE -ne 0) { throw "Installation error" }; Start-Job -ScriptBlock { Start-Sleep -Seconds 3; Start-Process "http://127.0.0.1:5000" } | Out-Null; & ".\.venv\Scripts\python.exe" -m flask --app app run --port 5000
```

Дождитесь завершения установки.

Если браузер не открылся автоматически, перейдите по адресу:

http://127.0.0.1:5000

Не закрывайте консоль во время использования программы.

---

<p align="center">
  <img src="assets/logo.webp" width="80">
  <br>
  <b>Webhook Studio 7.0</b>
  <br>
  Создано с ❤️ by Oxolo
  <br>
  © 2026
</p>
