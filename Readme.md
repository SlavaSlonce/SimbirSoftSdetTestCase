### SDET-практикум

#### от IT-компании SimbirSoft

# Тестовое задание:

Создать проект UI-автотестов по тест-кейсам, описанным ниже.

## Тест-кейсы:
1. Открыть браузер
2. Перейти по ссылке https://practice-automation.com/form-fields/

## Шаги:
   1. Заполнить поле Name
   2. Заполнить поле Password
   3. Из списка What is your favorite drink? выбрать `Milk` и `Coffee`
   4. Из списка What is your favorite color? выбрать Yellow
   5. В поле Do you like automation? выбрать любой вариант
   6. Поле Email заполнить строкой формата name@example.com
   7. В поле Message написать количество инструментов, описанных в пункте Automation tools,
   и написать инструмент из списка Automation tools, содержащий наибольшее количество символов
   8. Нажать на кнопку Submit
   Ожидаемый результат: появился алерт с текстом "Message received!"

## Использованные инструменты:

### Разрабатывалось и тестировалось на: Windows 10 (64-bit)
- Selenium Webdriver для браузер Chrome (Версия: 140.0.7339.208 (Официальная сборка) 64 бит);
- Фреймворк:  Python (Версия: 3.10.11) — PyTest;
- При поиске элементов на странице использованы сеслекторы: CSS, XPath, ID.
  
    ```
    Словарь для поиска элементов:
  
    locators = {
            "name_input": (By.ID, "name-input"),
            "password_input": (By.CSS_SELECTOR, "input[type='password']"),
            "drink_checkboxes": (By.XPATH, "input[@name='fav_drink']"),
            "color_radios": (By.XPATH, "input[@name='fav_color']"),
            "automation_select": (By.ID, "automation"),
            "email_input": (By.ID, "email"),
            "message_textarea": (By.ID, "message"),
            "submit_button": (By.XPATH, "//button[@id='submit-btn']"),
            "tools_list": (By.CSS_SELECTOR, "form#feedbackForm ul li")
        }
    ```
    Словарь получен на основе анализа HTML-структуры станицы.


### Для запуска тестов и генерации отчетов предварительно должны быть установлены:
- Git
- Python
- Java
- Allure
- Chrome Browser

## Порядок запуска тестов и генерация allure-отчета



1. Клонировать проект с GitHub
    ```bash
    git clone https://github.com/SlavaSlonce/SimbirSoftSdetTestCase.git
    ```
2. Перейти в папку проекта
    ```bash
        cd SimbirSoftSdetTestCase
    ```
3. Создать виртуальное окружение и активировать его
   ```bash
   # Windows
    python -m venv .venv 
   .venv\Scripts\activate

   # Linux/macOS
    python3 -m venv .venv
   .venv/bin/activate
   ```
4. Установить зависимости
    ```bash
    pip install -r requirements.txt
    ```
5. Запустить тесты
    ```bash
      pytest -s .
    ```
   Параметр `-s` указывает `pytest`у не перехватывать поток ввода - нужен если интересно что будут выводить команды `print` (можно не указывать).
    Точка в конце команды запуска тестов указывает что каталог запуска является коневым (можно не указывать).
6. Сгенерировать отчеты
    <br>Папка `allure-resulst` создаётся автоматически при запуске тестов.
    ```bash
   allure generate ./allure-results -o ./allure-report --clean
   ```
   и просто открыть в браузере файл `./allure-report/index.html`.

    Или, как в моём случае, отчет сразу открывается в браузере:
    ```bash
      allure serve ./allure-results
    ```
   Отчет, который сгенерировал `alluere` после запуска тестов из этого проекта на изображении ниже, либо по адресу: `docs/allure_report.png`.
    ![./docs/allure_report.png](./docs/allure_report.png "Мой отчет allure")


## Что понравилась в тестовой форме:
- Симпатичный шрифт,
- минималистичное оформление полей формы.

## Что не понравилось:
- Элементы `LABEL` не имеют аттрибута принадлежности полю ввода (`for="EL-ID"` - придирка).
- Список `Automation tools` никак не идентифицирован (нет никаких аттрибутов). 
В случае существования нескольких таких списков в форме, доступ к конкретному 
списку возможен только по индексу, что может привести к ошибкам.
- Вёрстка страницы построена таким образом, что кнопка отправки формы при обращении
к ней "в лоб" не кликабельна (возможно её перекрывает какой-то элемент на странице). 
Вызвать у этой кнопки событие `click` получилось только с принудительным скроллом до неё так:
  ```bash
  btn = self.wait_for(self.locators["submit_button"], clickable=True)
  self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
  # self.driver.execute_script("arguments[0].click();", btn)
  time.sleep(2)
  btn.click() # Без принудительного скролла на кнопку клик не работает (возможно кнопка чем-то перекрыта)
  ```
