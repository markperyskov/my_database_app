import psycopg2

DB_PASSWORD = " YOUR PASSWORD"

def connect():
    return psycopg2.connect(
        dbname="phonebook",
        user="postgres",
        password=DB_PASSWORD,
        host="localhost",
        port="5432"
    )

def main():
    try:
        conn = connect()
        print("Подключение к базе данных phonebook успешно")

        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS contacts (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100),
                    phone VARCHAR(20)
                );
            """)
            conn.commit()
            print("Таблица 'contacts' готова")

        while True:
            print("\n1. Добавить контакт")
            print("2. Показать контакты")
            print("3. Выход")
            choice = input("Выбери действие (1/2/3): ")

            if choice == "1":
                name = input("Введи имя:")
                phone = input("Введи телефон: ")
                with conn.cursor() as cur:
                    cur.execute("INSERT INTO contacts (name, phone) VALUES (%s, %s);", (name, phone))
                    conn.commit()
                print(f"Контакт {name} сохранен в базу")

            elif choice == "2":
                with conn.cursor() as cur:
                    cur.execute("SELECT name, phone FROM contacts;")
                    rows = conn.fetchall()
                    if not rows:
                        print("Список пуст.")
                    else:
                        print("\n--- СПРАВОЧНИК ---")
                        for row in rows:
                            print(f"Имя: {row[0]} | Тел: {row[1]}")
                        print("------------------")

            elif choice == "3":
                print("Выходим...")
                break

    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    main()                