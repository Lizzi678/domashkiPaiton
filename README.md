# domashkiPaiton это для дзшки  и тд
по курсу автоматизации              

## Lesson 10: PageObject + Allure

### Запуск тестов и формирование отчёта

1. Установить зависимости:
pip install -r requirements.txt
2. Запустить тесты с сохранением результатов:
pytest lesson_10 --alluredir=allure-results

### Просмотр отчёта
allure serve allure-results

Отчёт откроется в браузере автоматически.