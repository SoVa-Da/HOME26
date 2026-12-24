#1
import sqlite3

con = sqlite3.connect("books.db")
cur = con.cursor()
cur.execute("PRAGMA foreign_keys = ON")  
query_authors = """CREATE TABLE IF NOT EXISTS Authors (id BIGINT PRIMARY KEY, First_Name VARCHAR(50) NOT NULL, Last_Name VARCHAR(50) NOT NULL, Birth_Year INT NULL, Death_Year INT NULL, Bio TEXT NULL);"""

query_books = """CREATE TABLE IF NOT EXISTS Books ( id BIGINT PRIMARY KEY, Title VARCHAR(255) NOT NULL, Published_Date INT NULL, Author_id BIGINT NOT NULL, FOREIGN KEY (Author_id) REFERENCES Authors(id));"""

cur.execute(query_authors)
cur.execute(query_books)

authors = [
    (1, "Артур Конан", "Дойл", 1859, 1930, "Британский писатель, создатель Шерлока Холмса."),
    (2, "Агата", "Кристи", 1890, 1976, "Британская писательница, королева детектива."),
    (3, "Борис", "Акунин", 1956, None, "Псевдоним Григория Чхартишвили, автор серии об Эрасте Фандорине."),
    (4, "Макс", "Фрай", 1965, None, "Псевдоним Светланы Мартынчик, автор цикла «Лабиринты Эхо»."),
    (5, "Татьяна", "Мужицкая", 1972, None, "Российский психолог, бизнес-тренер и писательница."),
]

books = [
    (1, "Этюд в багровых тонах", 1887, 1),
    (2, "Собака Баскервилей", 1902, 1),
    (3, "Убийство в «Восточном экспрессе»", 1934, 2),
    (4, "Убийство Роджера Экройда", 1926, 2),
    (5, "Азазель", 1998, 3),
    (6, "Турецкий гамбит", 1998, 3),
    (7, "Чужак", 1996, 4),
    (8, "Простые волшебные вещи", 1997, 4),
    (9, "НЛП твоей судьбы", 2017, 5),
    (10, "Мне все льзя", 2019, 5),
]

cur.executemany("INSERT OR IGNORE INTO Authors VALUES (?, ?, ?, ?, ?, ?);", authors)
cur.executemany("INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?);", books)
con.commit()


#2

def show_books():
    results = cur.execute("SELECT * FROM Books;")
    for result in results:
        print(result)


def show_authors():
    results = cur.execute("SELECT * FROM Authors;")
    for result in results:
        print(result)


#3

def add_book():
    book_id = int(input("Введите id книги: "))
    title = input("Введите название книги: ")
    published_date = int(input("Введите год публикации: "))
    author_id = int(input("Введите id автора: "))
    cur.execute("INSERT INTO Books VALUES (?, ?, ?, ?);",
                (book_id, title, published_date, author_id))
    con.commit()


def add_author():
    author_id = int(input("Введите id автора: "))
    first_name = input("Введите имя: ")
    last_name = input("Введите фамилию: ")
    birth_year = int(input("Введите год рождения: "))
    death_year = input("Введите год смерти (Enter, если автор жив): ")
    if death_year == "":
        death_year = None
    else:
        death_year = int(death_year)
    bio = input("Введите краткую биографию: ")
    cur.execute("INSERT INTO Authors VALUES (?, ?, ?, ?, ?, ?);",
                (author_id, first_name, last_name, birth_year, death_year, bio))
    con.commit()


#4

print("Меню программы:")
print("1) Отобразить данные об авторах;")
print("2) Отобразить данные о книгах;")
print("3) Добавить нового автора;")
print("4) Добавить новую книгу;")
print()
choice = input("Введите соответствующее число (1-4): ")

if choice == "1":
    show_authors()
elif choice == "2":
    show_books()
elif choice == "3":
    add_author()
elif choice == "4":
    add_book()
else:
    print("Введено неверное значение")