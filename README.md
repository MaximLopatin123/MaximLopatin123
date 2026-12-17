# Максим Лопатин · AI Engineer

Разрабатываю **IQCall** — систему, которая помогает руководителю отдела продаж проверять договорённости по звонкам. Работаю с распознаванием речи, локальными языковыми моделями и данными amoCRM.

[Telegram](https://t.me/Pezzonovanteeeq)　·　[Почта](mailto:ml0061419@gmail.com)　·　[English](https://github.com/MaximLopatin123/MaximLopatin123/blob/main/README.en.md)

## IQCall

> **Пример · 00:18**　«В пятницу до 16:00 пришлю смету».

Как проверить, что менеджер действительно назвал срок? В IQCall я связал выводы модели с фрагментами записи. Руководитель может открыть нужную реплику и услышать её в контексте.

- **Речь и LLM.** Подключил GigaAM и Whisper для расшифровки звонков, Qwen через Ollama — для анализа разговора и оценки по критериям отдела продаж.
- **Проверка ответов.** Если модель склеивает две реплики в одну цитату, валидатор запрашивает исправление. При повторной ошибке система останавливает разбор.
- **Интеграция с amoCRM.** Объединил звонки и историю сделки. Разграничил доступ к записям и отчётам по компаниям и отделам.

[Разбор архитектуры IQCall](https://github.com/MaximLopatin123/MaximLopatin123/blob/main/IQCall.md)　·　[Пример проверки цитат на Python](https://github.com/MaximLopatin123/MaximLopatin123/tree/main/evidence)

### ChatGPT и локальная Qwen для работы с документами

Спроектировал архитектуру помощника для подготовки коммерческих предложений, протоколов встреч и отчётов. По моей схеме **Qwen** на локальном сервере находит нужные условия в загруженных документах и расшифровках. **ChatGPT** получает разрешённые обезличенные данные и составляет черновик. Реквизиты клиента IQCall подставляет в документ локально.

**Стек**　Python · Flask · SQLAlchemy · SQLite · Ollama · JavaScript · Linux · Nginx · Gunicorn

## Веб-проекты

| [Дом Лидер ↗](https://maximlopatin123.github.io/domlider-demo/) | [Деколь Мебель ↗](https://maximlopatin123.github.io/dekol-mebel-demo/) |
| :--- | :--- |
| [![Дом Лидер, дом в сосновом лесу](https://raw.githubusercontent.com/MaximLopatin123/MaximLopatin123/main/assets/dom-lider.jpg)](https://maximlopatin123.github.io/domlider-demo/) | [![Деколь Мебель, кухня с деревянными фасадами](https://raw.githubusercontent.com/MaximLopatin123/MaximLopatin123/main/assets/dekol.jpg)](https://maximlopatin123.github.io/dekol-mebel-demo/) |
| Каталог домов с планировками и интерактивной 3D-моделью на Three.js. | Каталог из 68 моделей мебели с галереями и навигацией по категориям. |
| [Демо](https://maximlopatin123.github.io/domlider-demo/) · [Код](https://github.com/MaximLopatin123/domlider-demo) | [Демо](https://maximlopatin123.github.io/dekol-mebel-demo/) · [Код](https://github.com/MaximLopatin123/dekol-mebel-demo) |
