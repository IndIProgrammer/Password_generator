import math as m
import random

print('''Генератор паролей 2000
Устали выдумывать пароли из головы? Генератор паролей "2000" поможет вам в генерации надёжных паролей.
''')

# Доступные категории символов
alf_low = 'qwertyuiopasdfghjklzxcvbnm'
alf_up = 'QWERTYUIOPASDFGHJKLZXCVBNM'
digits = '0123456789'
specials = '!@#$%^&*'


def ask_yes_no(prompt):
    """Запрос да/нет с возможностью выхода по 0."""
    while True:
        ans = input(f"{prompt} (да/нет, 0 — выход): ").strip().lower()
        if ans == "0":
            return None
        if ans in ("да", "нет"):
            return ans == "да"
        print("Пожалуйста, ответьте 'да', 'нет' или '0' для выхода.")


def generate_password(length, selected):
    """Генерация пароля с гарантией символа из каждой выбранной категории."""
    password_chars = [random.choice(pool) for pool in selected]
    all_allowed = "".join(selected)
    for _ in range(length - len(password_chars)):
        password_chars.append(random.choice(all_allowed))
    random.shuffle(password_chars)
    return "".join(password_chars), all_allowed


def main():
    while True:
        # --- Меню ---
        print("\n" + "=" * 29)
        print("            МЕНЮ")
        print("=" * 29)
        print("1 — Сгенерировать пароль")
        print("0 — Выход")
        print("=" * 29)

        choice = input("Выберите пункт меню: ").strip()
        if choice == "0":
            print("Программа завершена.")
            break
        if choice != "1":
            print("Неверный пункт меню. Попробуйте снова.")
            continue

        # --- Ввод и проверка длины пароля ---
        while True:
            input_len = input("Введите длину пароля (6-20, 0 — выход): ").strip()
            if input_len == "0":
                print("Возврат в меню.")
                break
            if input_len.isdigit():
                length = int(input_len)
                if 6 <= length <= 20:
                    break
            print("Ошибка: введите целое число от 6 до 20 или 0 для выхода.")

        if input_len == "0":
            continue

        # --- Выбор категорий ---
        print("Выберите категории символов (строчные, заглавные, цифры, спецсимволы):")
        selected = []
        exit_requested = False

        for prompt, pool in [
            ("Включить строчные?", alf_low),
            ("Включить заглавные?", alf_up),
            ("Включить цифры?", digits),
            ("Включить спецсимволы?", specials),
        ]:
            result = ask_yes_no(prompt)
            if result is None:
                exit_requested = True
                break
            if result:
                selected.append(pool)

        if exit_requested:
            print("Возврат в меню.")
            continue

        # Проверка, что выбрана хотя бы одна категория
        if not selected:
            print("Вы не выбрали ни одной категории! Попробуйте снова.\n")
            continue

        # --- Генерация пароля ---
        password, all_allowed = generate_password(length, selected)

        # Расчёт энтропии и оценка надёжности
        alphabet_size = len(all_allowed)
        entropy = m.log2(alphabet_size ** length)

        if entropy < 30:
            reliability = "Очень слабый"
        elif entropy < 50:
            reliability = "Слабый"
        elif entropy < 70:
            reliability = "Средний"
        elif entropy < 90:
            reliability = "Хороший"
        else:
            reliability = "Отличный"

        # Вывод результатов
        print(f"\nСгенерированный пароль: {password}")
        print("-" * 29)
        print(f"Длина: {length} символов")
        print(f"Категорий: {len(selected)} из 4")
        print(f"Энтропия: {entropy:.2f} бит")
        print(f"Надёжность: {reliability}")
        print("-" * 29)


if __name__ == "__main__":
    main()