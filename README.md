# UML diagrams — навчальні завдання

## Інструмент
Для створення діаграм використано **PlantUML**. Файли `.puml` містять вихідний код діаграм; їх можна відкрити у VS Code (розширення PlantUML), IntelliJ IDEA або на PlantUML Server.

## Структура проєкту
- `task1_use_case_cinema.puml` — Use Case: бронювання квитків у кінотеатрі.
- `task2_class_library.puml` — Class: керування бібліотекою.
- `task3_sequence_order.puml` — Sequence: оформлення замовлення в онлайн-магазині.
- `task4_activity_registration.puml` — Activity: реєстрація користувача.
- `task5_component_food_order.puml` — Component: онлайн-замовлення їжі.
- `task6_online_store_use_case.puml` — Use Case для узгодженого проєкту «Онлайн-магазин».
- `task6_online_store_class.puml` — Class для узгодженого проєкту «Онлайн-магазин».
- `task6_online_store_payment_sequence.puml` — Sequence: оплата замовлення в онлайн-магазині.

## Як переглянути діаграми
1. Встановіть Java та PlantUML або розширення PlantUML для VS Code.
2. Відкрийте будь-який `.puml` файл.
3. У VS Code виконайте команду **PlantUML: Preview Current Diagram**.
4. За потреби експортуйте діаграму у PNG або SVG.

## Git
Проєкт підготовлено для завантаження в Git-репозиторій:
```bash
git init
git add .
git commit -m "Add UML diagrams for coursework"
git branch -M main
git remote add origin https://github.com/USERNAME/REPOSITORY.git
git push -u origin main
```
Замініть URL на адресу власного GitHub/GitLab репозиторію. Після push додайте посилання на репозиторій у відповідь до завдання.
