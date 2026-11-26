import sys
from PyQt6.QtWidgets import QWidget, QPushButton, QComboBox, QLabel, QLineEdit
from PyQt6.QtWidgets import QMessageBox, QApplication, QTableWidget, QTableWidgetItem, QAbstractItemView, QLCDNumber
import csv
import sqlite3
flag = 0

conn = sqlite3.connect('library.db')
cursor = conn.cursor()
cursor.execute('DROP TABLE IF EXISTS books')
cursor.execute('''
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    author TEXT NOT NULL,
    title TEXT NOT NULL,
    genre TEXT NOT NULL,
    price REAL NOT NULL,
    rating REAL NOT NULL
)
''')
cursor.execute('DELETE FROM books')
library_data = {
    "Лев Толстой": [
        ("Война и мир", "Роман-эпопея", 1250.0, 4.92),
        ("Анна Каренина", "Роман", 890.0, 4.88),
        ("Воскресение", "Роман", 650.0, 4.75),
        ("Детство", "Повесть", 420.0, 4.68),
        ("Отрочество", "Повесть", 410.0, 4.62),
        ("Юность", "Повесть", 430.0, 4.65),
        ("Казаки", "Повесть", 480.0, 4.70),
        ("Хаджи-Мурат", "Повесть", 510.0, 4.84),
        ("Смерть Ивана Ильича", "Повесть", 390.0, 4.81),
        ("Крейцерова соната", "Повесть", 440.0, 4.73)
    ],
    "Фёдор Достоевский": [
        ("Преступление и наказание", "Роман", 780.0, 4.95),
        ("Идиот", "Роман", 820.0, 4.90),
        ("Братья Карамазовы", "Роман", 1100.0, 4.96),
        ("Бесы", "Роман", 860.0, 4.87),
        ("Подросток", "Роман", 740.0, 4.72),
        ("Белые ночи", "Повесть", 380.0, 4.85),
        ("Игрок", "Роман", 490.0, 4.79),
        ("Записки из подполья", "Повесть", 450.0, 4.83),
        ("Записки из Мёртвого дома", "Повесть", 590.0, 4.80),
        ("Униженные и оскорблённые", "Роман", 670.0, 4.78)
    ],
    "Антон Чехов": [
        ("Вишнёвый сад", "Пьеса", 420.0, 4.82),
        ("Чайка", "Пьеса", 400.0, 4.77),
        ("Три сестры", "Пьеса", 410.0, 4.79),
        ("Дядя Ваня", "Пьеса", 390.0, 4.80),
        ("Дама с собачкой", "Рассказ", 350.0, 4.86),
        ("Палата № 6", "Повесть", 460.0, 4.89),
        ("Человек в футляре", "Рассказ", 340.0, 4.76),
        ("Ионыч", "Рассказ", 330.0, 4.71),
        ("Каштанка", "Рассказ", 370.0, 4.88),
        ("Толстый и тонкий", "Рассказ", 320.0, 4.74)
    ],
    "Александр Пушкин": [
        ("Евгений Онегин", "Роман в стихах", 640.0, 4.94),
        ("Капитанская дочка", "Роман", 520.0, 4.91),
        ("Дубровский", "Роман", 470.0, 4.83),
        ("Пиковая дама", "Повесть", 410.0, 4.87),
        ("Медный всадник", "Поэма", 390.0, 4.85),
        ("Руслан и Людмила", "Поэма", 550.0, 4.89),
        ("Борис Годунов", "Трагедия", 460.0, 4.78),
        ("Станционный смотритель", "Повесть", 360.0, 4.81),
        ("Метель", "Повесть", 350.0, 4.80),
        ("Выстрел", "Повесть", 350.0, 4.82)
    ],
    "Михаил Булгаков": [
        ("Мастер и Маргарита", "Роман", 850.0, 4.97),
        ("Собачье сердце", "Повесть", 540.0, 4.93),
        ("Белая гвардия", "Роман", 720.0, 4.86),
        ("Роковые яйца", "Повесть", 480.0, 4.79),
        ("Морфий", "Рассказ", 430.0, 4.84),
        ("Записки юного врача", "Цикл рассказов", 590.0, 4.90),
        ("Иван Васильевич", "Пьеса", 450.0, 4.88),
        ("Дни Турбиных", "Пьеса", 470.0, 4.81),
        ("Театральный роман", "Роман", 510.0, 4.76),
        ("Бег", "Пьеса", 440.0, 4.78)
    ],
    "Николай Гоголь": [
        ("Мёртвые души", "Поэма", 690.0, 4.90),
        ("Ревизор", "Комедия", 460.0, 4.87),
        ("Тарас Бульба", "Повесть", 530.0, 4.85),
        ("Вий", "Повесть", 440.0, 4.89),
        ("Шинель", "Повесть", 390.0, 4.82),
        ("Нос", "Повесть", 380.0, 4.79),
        ("Вечера на хуторе близ Диканьки", "Сборник", 620.0, 4.91),
        ("Женитьба", "Комедия", 410.0, 4.75),
        ("Портрет", "Повесть", 420.0, 4.84),
        ("Невский проспект", "Повесть", 400.0, 4.77)
    ],
    "Иван Тургенев": [
        ("Отцы и дети", "Роман", 580.0, 4.86),
        ("Муму", "Рассказ", 340.0, 4.78),
        ("Записки охотника", "Сборник", 610.0, 4.83),
        ("Дворянское гнездо", "Роман", 520.0, 4.77),
        ("Рудин", "Роман", 490.0, 4.71),
        ("Накануне", "Роман", 500.0, 4.73),
        ("Ася", "Повесть", 410.0, 4.84),
        ("Первая любовь", "Повесть", 430.0, 4.85),
        ("Вешние воды", "Повесть", 450.0, 4.79),
        ("Бежин луг", "Рассказ", 350.0, 4.80)
    ],
    "Стивен Кинг": [
        ("Сияние", "Ужасы", 890.0, 4.91),
        ("Оно", "Ужасы", 1350.0, 4.93),
        ("Зелёная миля", "Драма", 790.0, 4.96),
        ("Побег из Шоушенка", "Драма", 680.0, 4.95),
        ("Кладбище домашних животных", "Ужасы", 820.0, 4.88),
        ("Мизери", "Триллер", 750.0, 4.89),
        ("11/22/63", "Фантастика", 1150.0, 4.94),
        ("Тёмная башня: Стрелок", "Фэнтези", 710.0, 4.82),
        ("Кэрри", "Ужасы", 640.0, 4.79),
        ("Под куполом", "Фантастика", 1280.0, 4.84)
    ],
    "Агата Кристи": [
        ("Убийство в Восточном экспрессе", "Детектив", 620.0, 4.92),
        ("Десять негритят", "Детектив", 650.0, 4.95),
        ("Убийство Роджера Экройда", "Детектив", 590.0, 4.90),
        ("Смерть на Ниле", "Детектив", 610.0, 4.87),
        ("Убийства по алфавиту", "Детектив", 570.0, 4.84),
        ("Зло под солнцем", "Детектив", 560.0, 4.82),
        ("Объявлено убийство", "Детектив", 550.0, 4.81),
        ("Загадка Эндхауза", "Детектив", 540.0, 4.79),
        ("Пять поросят", "Детектив", 580.0, 4.85),
        ("Кривой домишко", "Детектив", 560.0, 4.83)
    ],
    "Джордж Оруэлл": [
        ("1984", "Антиутопия", 690.0, 4.94),
        ("Скотный двор", "Сатира", 490.0, 4.91),
        ("Фунты лиха в Париже и Лондоне", "Мемуары", 560.0, 4.78),
        ("Дни в Бирме", "Роман", 580.0, 4.75),
        ("Дочь священника", "Роман", 540.0, 4.68),
        ("Да здравствует фикус!", "Роман", 550.0, 4.72),
        ("Дорога на Уиган-Пирс", "Публицистика", 570.0, 4.74),
        ("Памяти Каталонии", "Мемуары", 610.0, 4.81),
        ("Глотнуть воздуха", "Роман", 530.0, 4.76),
        ("Записки о национализме", "Эссе", 450.0, 4.79)
    ],
    "Эрнест Хемингуэй": [
        ("Старик и море", "Повесть", 520.0, 4.90),
        ("Прощай, оружие!", "Роман", 680.0, 4.88),
        ("По ком звонит колокол", "Роман", 790.0, 4.89),
        ("Праздник, который всегда с тобой", "Мемуары", 640.0, 4.87),
        ("Фиеста", "Роман", 610.0, 4.82),
        ("Иметь и не иметь", "Роман", 570.0, 4.76),
        ("За рекой, в тени деревьев", "Роман", 590.0, 4.71),
        ("Острова в океане", "Роман", 710.0, 4.79),
        ("Зелёные холмы Африки", "Документалистика", 600.0, 4.74),
        ("Снега Килиманджаро", "Рассказ", 480.0, 4.84)
    ],
    "Рэй Брэдбери": [
        ("451 градус по Фаренгейту", "Антиутопия", 630.0, 4.92),
        ("Вино из одуванчиков", "Повесть", 650.0, 4.91),
        ("Марсианские хроники", "Фантастика", 670.0, 4.89),
        ("Лето, прощай", "Роман", 560.0, 4.78),
        ("Надвигается беда", "Фэнтези", 590.0, 4.83),
        ("Человек в картинках", "Сборник", 610.0, 4.85),
        ("Лекарство от меланхолии", "Сборник", 580.0, 4.84),
        ("Золотые яблоки Солнца", "Сборник", 570.0, 4.81),
        ("Смерть — дело одинокое", "Детектив", 550.0, 4.77),
        ("Канун всех святых", "Фэнтези", 520.0, 4.82)
    ],
    "Эрих Мария Ремарк": [
        ("Три товарища", "Роман", 740.0, 4.95),
        ("На Западном фронте без перемен", "Роман", 660.0, 4.93),
        ("Триумфальная арка", "Роман", 760.0, 4.92),
        ("Жизнь взаймы", "Роман", 650.0, 4.89),
        ("Чёрный обелиск", "Роман", 710.0, 4.87),
        ("Ночь в Лиссабоне", "Роман", 630.0, 4.86),
        ("Возвращение", "Роман", 640.0, 4.84),
        ("Время жить и время умирать", "Роман", 680.0, 4.88),
        ("Искра жизни", "Роман", 670.0, 4.90),
        ("Тени в раю", "Роман", 690.0, 4.81)
    ],
    "Братья Стругацкие": [
        ("Пикник на обочине", "Фантастика", 640.0, 4.94),
        ("Трудно быть богом", "Фантастика", 620.0, 4.93),
        ("Понедельник начинается в субботу", "Фантастика", 650.0, 4.92),
        ("Обитаемый остров", "Фантастика", 690.0, 4.86),
        ("Улитка на склоне", "Фантастика", 590.0, 4.80),
        ("Град обреченный", "Фантастика", 710.0, 4.88),
        ("Жук в муравейнике", "Фантастика", 610.0, 4.85),
        ("За миллиард лет до конца света", "Фантастика", 580.0, 4.89),
        ("Отель «У Погибшего Альпиниста»", "Детектив", 600.0, 4.84),
        ("Сказка о Тройке", "Сатира", 570.0, 4.82)
    ],
    "Джек Лондон": [
        ("Мартин Иден", "Роман", 680.0, 4.94),
        ("Белый Клык", "Повесть", 540.0, 4.91),
        ("Зов предков", "Повесть", 490.0, 4.89),
        ("Морской волк", "Роман", 620.0, 4.87),
        ("Сердца трёх", "Приключения", 650.0, 4.85),
        ("Любовь к жизни", "Рассказ", 390.0, 4.90),
        ("Железная пята", "Антиутопия", 580.0, 4.78),
        ("Время-не-ждёт", "Роман", 600.0, 4.81),
        ("Лунная долина", "Роман", 640.0, 4.79),
        ("Смок Беллью", "Сборник", 560.0, 4.83)
    ]
}
titles = []
records = []
for author, works in library_data.items():
    for title, genre, price, rating in works:
        titles.append((title, price, price // 10, author, genre, rating))
        records.append((author, title, genre, price, rating))
cursor.executemany('''
INSERT INTO books (author, title, genre, price, rating)
VALUES (?, ?, ?, ?, ?)
''', records)
conn.commit()
best_books = [["Александр Пушкин", "Евгений Онегин", "Роман в стихах", 450, 5],
              ["Александр Пушкин", "Капитанская дочка", "Повесть", 320, 5],
              ["Александр Пушкин", "Сказка о царе Салтане", "Сказка", 400, 5],
              ["Лев Толстой", "Война и мир", "Роман-эпопея", 850, 5],
              ["Лев Толстой", "Анна Каренина", "Роман", 560, 5],
              ["Фёдор Достоевский", "Преступление и наказание", "Роман", 450, 5],
              ["Фёдор Достоевский", "Идиот", "Роман", 480, 5],
              ["Фёдор Достоевский", "Братья Карамазовы", "Роман", 650, 5],
              ["Антон Чехов", "Дама с собачкой", "Рассказ", 190, 5],
              ["Николай Гоголь", "Мёртвые души", "Поэма в прозе", 420, 5]]
balik = 0
with open("activate_promos.txt", "a", encoding="utf-8") as f:
    pass
with open("your_books.csv", "a", encoding="utf-8") as fi:
    pass
curr_choise = "Взята на время"


class Libray(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(200, 50, 1000, 1000)
        self.setWindowTitle("библиотека")

        self.title = QLabel("Добро пожаловать в электронную библиотеку.\n"
                            "Здесь вы можете купить или взять книжку на время.", self)
        self.title.setStyleSheet("font-size: 24px;")

        self.choise = QComboBox(self)
        self.choise.addItems(["Взять на время", "Купить"])
        self.choise.move(20, 100)
        self.choise.setFixedSize(110, 30)
        self.choise.currentTextChanged.connect(self.show_or_hide)

        self.note = QLabel("Учтите, что если вы не успеете здать книгу вовремя\n"
                           "то нужно будет выплатить штрай в размере 10руб за каждый просроченный день", self)
        self.note.setStyleSheet("font-size: 17px;")
        self.note.move(20, 180)

        self.table_best = QTableWidget(self)
        self.table_best.setFixedSize(625, 330)
        self.table_best.move(0, 500)
        self.table_best.setEnabled(False)
        self.table_best.setRowCount(len(best_books))
        self.table_best.setColumnCount(5)
        self.table_best.setColumnWidth(1, 150)
        self.table_best.setColumnWidth(0, 150)
        headers = ["Название", "Автор", "Жанр", "Цена", "Рейтинг"]
        self.table_best.setHorizontalHeaderLabels(headers)

        self.table_name = QLabel("лучшие книги этого месяца", self)
        self.table_name.move(0, 470)
        self.table_name.hide()
        self.table_name.setStyleSheet("font-size: 20px;")
        for i in range(len(best_books)):
            for j in range(5):
                self.table_best.setItem(i, j, QTableWidgetItem(str(best_books[i][j])))

        self.table_search = QTableWidget(self)
        self.table_search.setFixedSize(625, 330)
        self.table_search.move(0, 500)
        self.table_search.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table_search.setColumnCount(5)
        self.table_search.setRowCount(150)
        self.table_search.setColumnWidth(0, 130)
        self.table_search.setColumnWidth(1, 130)

        self.buy = QComboBox(self)
        self.buy.addItems(["Поиск", "Топ-10"])
        self.buy.move(0, 400)
        self.buy.setFixedSize(110, 30)
        self.buy.currentTextChanged.connect(self.show_or_hide)

        self.search = QComboBox(self)
        self.search.addItems(["Поиск по Автору", "Поиск по названию", "Поиск по жанру",
                              "Поиск по цене", "Поиск по рейтингу"])
        self.search.move(650, 500)
        self.search.currentTextChanged.connect(self.show_or_hide)

        self.search_label = QLineEdit(self)
        self.search_label.move(800, 500)
        self.search_label.setFixedSize(170, 20)

        self.search_but = QPushButton("Найти", self)
        self.search_but.move(800, 530)
        self.search_but.setFixedSize(170, 20)
        self.search_but.clicked.connect(self.searching)

        self.profile_but = QPushButton("Профиль", self)
        self.profile_but.move(900, 50)
        self.profile_but.clicked.connect(self.open_profile)

        self.more_or_less = QComboBox(self)
        self.more_or_less.addItems(["Больше", "Меньше"])
        self.more_or_less.move(670, 530)

        self.buy_label = QLineEdit("Введите название книги", self)
        self.buy_label.move(630, 700)
        self.buy_label.setFixedSize(200, 20)

        self.buy_but = QPushButton("Купить", self)
        self.buy_but.move(650, 650)
        self.buy_but.clicked.connect(self.buing)

    def show_or_hide(self):
        global curr_choise
        if self.choise.currentText() == "Взять на время":
            curr_choise = "Взята на время"
            self.note.show()
        else:
            self.note.hide()
            curr_choise = "Куплена"
        if self.buy.currentText() == "Топ-10":
            self.table_best.show()
            self.table_name.show()
            self.search.hide()
            self.search_label.hide()
            self.table_search.hide()
            self.search_but.hide()
            self.more_or_less.hide()
            self.buy_but.hide()
            self.buy_label.hide()
        else:
            self.table_best.hide()
            self.table_name.hide()
            self.search.show()
            self.search_label.show()
            self.table_search.show()
            self.search_but.show()
            self.more_or_less.hide()
            self.buy_but.show()
            self.buy_label.show()
            if self.search.currentText() == "Поиск по цене" or self.search.currentText() == "Поиск по рейтингу":
                self.more_or_less.show()

    def closeEvent(self, event):  # окно при закрытии
        reply = QMessageBox.question(self, "Выход", "Вы точно хотите выйти?")
        if reply == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()

    def searching(self):
        c = 1
        if self.choise.currentText() == "Взять на время":
            c = 10
        con = sqlite3.connect("library.db")
        cur = con.cursor()
        result = []
        if self.search.currentText() == "Поиск по Автору":
            result = cur.execute(
                """SELECT author, title, genre, price, rating FROM books
                WHERE author LIKE ?""",
                (f"%{self.search_label.text()}%",),
            ).fetchall()
        if self.search.currentText() == "Поиск по названию":
            result = cur.execute(
                """SELECT author, title, genre, price, rating FROM books
                WHERE title LIKE ?""",
                (f"%{self.search_label.text()}%",),
            ).fetchall()
        if self.search.currentText() == "Поиск по жанру":
            result = cur.execute(
                """SELECT author, title, genre, price, rating FROM books
                WHERE genre LIKE ?""",
                (f"%{self.search_label.text()}%",),
            ).fetchall()
        if self.search.currentText() == "Поиск по цене":
            if not self.search_label.text().isdigit():
                QMessageBox.warning(self, "Ошибка поиска", "Введите число")
            else:
                if self.more_or_less.currentText() == "Больше":
                    result = cur.execute(
                        """SELECT author, title, genre, price, rating FROM books
                        WHERE price >= ?""",
                        (float(self.search_label.text()) // c,),
                    ).fetchall()
                else:
                    result = cur.execute(
                        """SELECT author, title, genre, price, rating FROM books
                        WHERE price <= ?""",
                        (float(self.search_label.text() // c),),
                    ).fetchall()
        if self.search.currentText() == "Поиск по рейтингу":
            if not self.search_label.text().isdigit():
                QMessageBox.warning(self, "Ошибка поиска", "Введите число")
            else:
                if self.more_or_less.currentText() == "Больше":
                    result = cur.execute(
                        """SELECT author, title, genre, price, rating FROM books
                        WHERE rating >= ?""",
                        (float(self.search_label.text()),),
                    ).fetchall()
                else:
                    result = cur.execute(
                        """SELECT author, title, genre, price, rating FROM books
                        WHERE rating <= ?""",
                        (float(self.search_label.text()),),
                    ).fetchall()
        self.table_search.clearContents()
        self.table_search.setRowCount(len(result))
        self.table_search.setColumnCount(5)
        self.table_search.setHorizontalHeaderLabels(
            ["Автор", "Название", "Жанр", "Цена", "Рейтинг"]
        )
        for i in range(len(result)):
            for j in range(5):
                if j == 3:
                    self.table_search.setItem(i, j, QTableWidgetItem(str(int(result[i][j] // c))))
                else:
                    self.table_search.setItem(i, j, QTableWidgetItem(str(result[i][j])))

    def buing(self):
        global balik
        global curr_choise
        flag = 0
        c = 1
        if curr_choise == "Взята на время":
            c = 10
        self.curr_buy = QMessageBox()
        self.curr_buy.setWindowTitle("Покупка")
        for i in titles:
            if i[0] == self.buy_label.text():
                flag = 1
                if i[1] // c <= balik:
                    balik -= i[1] // c
                    self.curr_buy.setText(f"Покупка успешно совершена. Текущий баланс: {balik}")
                    with open("your_books.csv", "a", encoding="utf-8", newline="") as file:
                        writer = csv.writer(file)
                        writer.writerow([i[0], i[3], i[4], i[1] // c, i[5]])
                else:
                    self.curr_buy.setText(f"Покупка не совершена. Недостаточно средств")
        if flag == 0:
            self.curr_buy.setText("Покупка не совершена. Книга не найдена")
        self.curr_buy.setIcon(QMessageBox.Icon.Information)
        self.curr_buy.exec()
        print(balik)

    def open_profile(self):
        self.profile = Profile()
        self.profile.show()


class Profile(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 600, 600)
        self.setWindowTitle("Профиль")

        self.label_name = QLabel("Профиль", self)
        self.label_name.setStyleSheet("font-size: 34px;")
        self.label_name.move(220, 0)

        self.pay_but = QPushButton("Пополнить баланс", self)
        self.pay_but.move(480, 30)
        self.pay_but.clicked.connect(self.pay_balance)

        self.pay_label = QLineEdit(self)
        self.pay_label.move(460, 65)

        self.balance = QLCDNumber(self)
        self.balance.display(balik)
        self.balance.move(530, 90)

        self.balance_label = QLabel("Баланс", self)
        self.balance_label.move(540, 115)
        self.balance_label.setStyleSheet("font-size: 15px;")

        self.promo_but = QPushButton("Использовать промокод", self)
        self.promo_but.move(450, 530)
        self.promo_but.clicked.connect(self.use_promo)

        self.promo = QLineEdit("Введите промокод", self)
        self.promo.move(460, 570)

        self.books = QTableWidget(self)
        self.books.setFixedSize(450, 330)
        self.books.move(0, 100)
        self.books.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.books.setColumnCount(6)
        self.books.setRowCount(150)
        row = 0
        with open("your_books.csv", "r", encoding="utf-8") as csvf:
            reader = csv.reader(csvf)
            for i in reader:
                if i == "":
                    continue
                for j in range(6):
                    if j != 5:
                        self.books.setItem(row, j, QTableWidgetItem(str(i[j])))
                    else:
                        if float(i[3]) < 200:
                            self.books.setItem(row, j, QTableWidgetItem("Взята на время"))
                        else:
                            self.books.setItem(row, j, QTableWidgetItem("Куплена"))
                row += 1

    def pay_balance(self):
        global balik
        global flag
        try:
            if flag == 0 and int(self.pay_label.text()) < 1260:
                self.balance.display(int(self.balance.value()) + int(self.pay_label.text()))
                balik += int(self.pay_label.text())
                flag = 1
            else:
                QMessageBox.warning(self, "Ошибка пополения", "Пополнить можно только один раз и не больше чем 1260руб")
        except ValueError:
            QMessageBox.warning(self, "Ошибка ввода", "Введите число")
        print(balik)

    def use_promo(self):
        global balik
        promos = ["FIRSTPROJECT", "NU11SXFG90", "ZOOPARTNER", "BOLIBRAYOK", "DEMENTIY", "GH5DBCV67NDX9"]
        with open("activate_promos.txt", "r", encoding="utf-8") as f:
            active_promos = f.readlines()
            if self.promo.text() in promos and self.promo.text() + "\n" not in active_promos:
                with open("activate_promos.txt", "a", encoding="utf-8") as file:
                    print(self.promo.text(), file=file)
                    QMessageBox.information(self, "Успешно", "Промокод активирован, пополнение баланса на 800руб")
                    self.balance.display(self.balance.value() + 800)
                    balik += 800
            else:
                if self.promo.text() not in promos:
                    QMessageBox.warning(self, "Ошибка", "Промокод не существует")
                if self.promo.text() + "\n" in active_promos:
                    QMessageBox.warning(self, "Ошибка", "Промокод уже использован")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Libray()
    ex.show()
    sys.exit(app.exec())
