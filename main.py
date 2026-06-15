# Сайт фреймворка: https://flet.dev
# Иконки взял с https://emojipedia.org/
import flet as ft  # Подключаем фреймворк Flet для создания графического интерфейса


# ЧАСТЬ 1: Логика ООП

# Родительский КЛАСС для всех будущих питомцев
class Pet:
    def __init__(self, name: str):  # Конструктор КЛАССА (метод __init__). Он инициализирует свойства ОБЪЕКТА
        self.name: str = name       # Свойство (атрибут): имя питомца
        self.sytost: int = 5        # Свойство (атрибут): уровень сытости
        self.radost: int = 5        # Свойство (атрибут): уровень радости

    def kormit(self):               # МЕТОД КЛАССА: отвечает за действие «покормить»
        if self.sytost < 10:
            self.sytost += 1        # Изменяем свойство сытости, но не выше 10

    def vremya_idet(self):          # МЕТОД КЛАССА: отвечает за симуляцию хода времени
        if self.sytost > 1:
            self.sytost -= 1        # Уменьшаем свойство сытости (не ниже 1)
        if self.radost > 1:
            self.radost -= 1        # Уменьшаем свойство радости (не ниже 1)


# Дочерний КЛАСС
class Cat(Pet):                     # Дочерний КЛАСС «Cat». Использует НАСЛЕДОВАНИЕ от родительского класса Pet
    def __init__(self, name: str):
        super().__init__(name)      # Вызываем конструктор родительского класса Pet
        self.poroda: str = "Кот"    # Добавляем новое уникальное свойство для КЛАССА Cat


    def murchat(self):              # Уникальный МЕТОД дочернего класса Cat
        if self.radost < 10:
            self.radost += 1        # МЕТОД изменяет свойство радости ОБЪЕКТА


# Дочерний КЛАСС
class Dog(Pet):                      # Дочерний КЛАСС «Dog». Тоже использует НАСЛЕДОВАНИЕ от класса Pet
    def __init__(self, name: str):
        super().__init__(name)       # Вызываем конструктор родительского класса Pet
        self.poroda: str = "Собака"  # Добавляем новое уникальное свойство для КЛАССА Dog


    def igrat(self):                # Уникальный МЕТОД дочернего класса Dog
        if self.radost < 10:
            self.radost += 1        # МЕТОД изменяет свойство радости ОБЪЕКТА



# ЧАСТЬ 2: Логика интерфейса

# Ссылка на документацию по управлению страницей (Page): https://flet.dev/docs/controls/page

def main(page: ft.Page):
    page.title = "Тамагочи"                 # Заголовок


    page.window.width = 360                 # Настройка параметров окна приложения
    page.window.height = 700
    page.window.resizable = False           # Запрещаем менять размеры окна

    page.horizontal_alignment = "center"    # Выравнивание элементов по центру
    page.adaptive = True                    # Адаптивный дизайн под операционную систему


    pitomec = None              # Переменная, в которой будет храниться ОБЪЕКТ (экземпляр класса) питомца


# Функции взаимодействия (Обработчики событий)

    def obnovit_ekran():            # Внутренняя функция для считывания свойств объекта и обновления экрана

        # Берем значения из свойств ОБЪЕКТА и передаем их элементам интерфейса
        text_statusa.value = f"{pitomec.poroda} {pitomec.name}"
        shkala_sytost.value = pitomec.sytost / 10       #сытость и радость измеряется от 1 до 10. Но ft.ProgressBar
        shkala_radost.value = pitomec.radost / 10       #по умолчанию принимает значения от 0.0 до 1.0.
                                                        #по этому делим на 10
        page.update()                                   # Перерисовываем интерфейс

# Функция создания ОБЪЕКТА при нажатии кнопки
    def sozdat_pitomca(e):
        nonlocal pitomec
        if not vvod_imeni.value:
            vvod_imeni.error_text = "Введите имя!"      # Выводим ошибку в элементе TextField
            page.update()
            return

        # Проверяем выбранное значение в Dropdown и создаем нужный ОБЪЕКТ
        if vibor_porodi.value == "Кот":
            pitomec = Cat(vvod_imeni.value)             # Создаем ОБЪЕКТ класса Cat
            kartinka_pitomca.src = "https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?w=200"
            knopka_razvlecheniya.content.value = "Помурчать 🐾"  # Меняем текст на кнопке
        else:
            pitomec = Dog(vvod_imeni.value)             # Создаем ОБЪЕКТ класса Dog
            kartinka_pitomca.src = "https://images.unsplash.com/photo-1543466835-00a7907e9de1?w=200"
            knopka_razvlecheniya.content.value = "Поиграть ⚽"

        # Меняем свойства видимости элементов интерфейса на True
        shkala_sytost.visible = True
        shkala_radost.visible = True
        kartinka_pitomca.visible = True
        text_statusa.visible = True
        knopka_kormleniya.visible = True
        knopka_razvlecheniya.visible = True
        knopka_den_proshel.visible = True

        obnovit_ekran()                 # Вызываем метод обновления экрана

    # Обработчик нажатия кнопки «Покормить»
    def pokormit(e):
        pitomec.kormit()                # Вызываем МЕТОД класса kormit() для нашего ОБЪЕКТА
        obnovit_ekran()

    # Обработчик нажатия кнопки «Развлечь»
    def razvlech(e):
        if isinstance(pitomec, Cat):    # Проверяем, экземпляром какого КЛАССА является наш ОБЪЕКТ
            pitomec.murchat()           # Если ОБЪЕКТ принадлежит классу Cat, вызываем МЕТОД murchat()
        elif isinstance(pitomec, Dog):
            pitomec.igrat()             # Если ОБЪЕКТ принадлежит классу Dog, вызываем МЕТОД igrat()
        obnovit_ekran()

    # Обработчик нажатия кнопки «Прошел день» (Логика финала игры)
    def den_proshel(e):
        # Проверяем свойства ОБЪЕКТА: если оба показателя равны 1 — это конец игры
        if pitomec.sytost == 1 and pitomec.radost == 1:
            text_statusa.value = f"💀 {pitomec.name} - улетел на радугу... 🌈\nВы проигнорировали его голод и скуку!"

            # Посмертная картинка (((
            kartinka_pitomca.src = "https://images.unsplash.com/photo-1558486012-817176f84c6d?w=300&q=80"
            kartinka_pitomca.visible = True

            # Скрываем элементы управления интерфейса
            shkala_sytost.visible = False
            shkala_radost.visible = False
            knopka_kormleniya.visible = False
            knopka_razvlecheniya.visible = False
            knopka_den_proshel.visible = False

            page.update()
        else:
            pitomec.vremya_idet() # Если условия смерти нет, вызываем МЕТОД vremya_idet() для уменьшения параметров ОБЪЕКТА
            obnovit_ekran()

    # Инициализация компонентов интерфейса

    # Элемент выпадающего списка для выбора животного
    # ft.Dropdown: https://flet.dev/docs/controls/dropdown
    vibor_porodi = ft.Dropdown(
        label="Кто это будет?",
        value="Кот",
        options=[ft.dropdown.Option("Кот"), ft.dropdown.Option("Собака")]
    )

    # Текстовое поле для ввода name(клички)
    # ft.TextField: https://flet.dev/docs/controls/textfield
    vvod_imeni = ft.TextField(label="Как назовём?")

    # Кнопка создания/инициализации игры
    # ft.Button https://flet.dev/docs/controls/elevatedbutton
    knopka_sozdat = ft.Button(content=ft.Text("Вдохнуть жизнь!"), on_click=sozdat_pitomca)

    # Графическая линия-разделитель в интерфейсе
    # ft.Divider: https://flet.dev/docs/controls/divider
    ft_line = ft.Divider()

    # Графический контейнер для отображения картинок питомцев и радуги
    # ft.Image: https://flet.dev/docs/controls/image
    kartinka_pitomca = ft.Image(src="", visible=False, width=200, height=200, fit="contain")

    # Текстовый блок для вывода имени и системных сообщений
    # ft.Text: https://flet.dev/docs/controls/text
    text_statusa = ft.Text(visible=False, size=18, weight="bold", text_align="center")

    # Графические шкалы (индикаторы) для визуализации сытости и радости
    # ft.ProgressBar: https://flet.dev/docs/controls/progressbar
    shkala_sytost = ft.ProgressBar(width=250, color="orange", bgcolor="#eeeeee", visible=False)
    shkala_radost = ft.ProgressBar(width=250, color="pink", bgcolor="#eeeeee", visible=False)

    # Кнопки для вызова игровых методов
    knopka_kormleniya = ft.Button(content=ft.Text("Покормить 🥩"), visible=False, on_click=pokormit)
    knopka_razvlecheniya = ft.Button(content=ft.Text("Развлечь"), visible=False, on_click=razvlech)
    knopka_den_proshel = ft.Button(content=ft.Text("Прошел день ⏳"), visible=False, on_click=den_proshel)

    # СБОРКА ИНТЕРФЕЙСА

    page.add(
        vibor_porodi,
        vvod_imeni,
        knopka_sozdat,
        ft_line,
        kartinka_pitomca,
        text_statusa,
        shkala_sytost,
        shkala_radost,
        knopka_kormleniya,
        knopka_razvlecheniya,
        knopka_den_proshel
    )


# Можно переключить на вэб версию )))
ft.run(main)
#ft.app(target=main, view=ft.AppView.WEB_BROWSER) # запуск в браузере
