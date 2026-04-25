import json
import os
import matplotlib.pyplot as plt
from datetime import datetime

FILE_NAME = "expenses.json"

def show_chart(expenses):
    selected_month = choose_month(expenses)
    if not selected_month:
        return

    expenses = [e for e in expenses if e.get("month") == selected_month]

    if not expenses:
        print("\nBrak danych do wykresu.\n")
        return

    category_sums = {}

    for e in expenses:
        cat = e["category"]
        category_sums[cat] = category_sums.get(cat, 0) + e["amount"]

    sorted_items = sorted(category_sums.items())

    categories = [cat.capitalize() for cat, _ in sorted_items]
    amounts = [amount for _, amount in sorted_items]
    total = sum(amounts)
    if total == 0:
        print("Brak danych.")
        return

    plt.figure(figsize=(8, 5))
    colors = plt.cm.tab20.colors
    bars = plt.bar(categories, amounts, color=colors[:len(categories)])

    # % nad słupkami
    for bar, amount in zip(bars, amounts):
        percent = (amount / total) * 100
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{percent:.1f}%",
            ha='center',
            va='bottom'
        )

    pretty_month = format_month(selected_month)
    plt.title(f"Wydatki według kategorii – {pretty_month}")
    plt.xlabel("Kategoria")
    plt.ylabel("Kwota (zł)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    print()

def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Błąd pliku JSON – reset danych.")
        return []

def save_expenses(expenses):
    """Zapisuje wydatki do pliku JSON"""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=4, ensure_ascii=False)

def get_float_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Podaj poprawną liczbę.\n")

def add_expense(expenses):
    """Dodawanie wydatku"""
    name = input("Podaj nazwę wydatku (np. paliwo, mięso): ").strip().title()
    amount = get_float_input("Podaj kwotę: ")
    category = choose_category(expenses).strip().lower()

    current_month = datetime.now().strftime("%Y-%m")

    expense = {
        "name": name,
        "amount": amount,
        "category": category,
        "month": current_month
    }

    expenses.append(expense)
    save_expenses(expenses)
    print(f"\nDodano wydatek do miesiąca {current_month}!\n")

def format_month(month_str):
    months_pl = {
        "01": "Styczeń", "02": "Luty", "03": "Marzec",
        "04": "Kwiecień", "05": "Maj", "06": "Czerwiec",
        "07": "Lipiec", "08": "Sierpień", "09": "Wrzesień",
        "10": "Październik", "11": "Listopad", "12": "Grudzień"
    }

    year, month = month_str.split("-")
    return f"{months_pl.get(month, month)} {year}"

def choose_month(expenses):
    months = list(set(e.get("month", "brak") for e in expenses))
    months.sort()

    if not months:
        print("\nBrak danych.\n")
        return None

    print("\nDostępne miesiące:")
    for i, m in enumerate(months, 1):
        print(f"{i}. {m}")

    try:
        choice = int(input("Wybierz miesiąc: "))
        return months[choice - 1]
    except (ValueError, IndexError):
        print("\nNiepoprawny wybór.\n")
        return None

def show_pie_chart(expenses):
    selected_month = choose_month(expenses)
    if not selected_month:
        return

    expenses = [e for e in expenses if e.get("month") == selected_month]

    if not expenses:
        print("\nBrak danych.\n")
        return

    category_sums = {}

    for e in expenses:
        cat = e["category"]
        category_sums[cat] = category_sums.get(cat, 0) + e["amount"]

    labels = [cat.capitalize() for cat in category_sums.keys()]
    sizes = list(category_sums.values())

    def make_autopct(values):
        def my_autopct(pct):
            total = sum(values)
            val = (pct * total) / 100
            return f"{pct:.1f}%\n({val:.2f} zł)"
        return my_autopct

    plt.figure()
    plt.pie(
        sizes,
        labels=labels,
        autopct=make_autopct(sizes)
    )

    plt.axis('equal')  # ładne koło

    pretty_month = format_month(selected_month)
    plt.title(f"Struktura wydatków – {pretty_month}")

    plt.show()

    print()

def show_expenses(expenses):
    if not expenses:
        print("\nBrak zapisanych wydatków.\n")
        return

    selected_month = choose_month(expenses)
    if not selected_month:
        return

    filtered = [e for e in expenses if e.get("month") == selected_month]

    print(f"\nLista wydatków ({selected_month}):")
    for i, e in enumerate(filtered, start=1):
        print(f"{i}. {e['name']} - {e['amount']} zł ({e['category'].capitalize()})")

    print()

def filter_by_category(expenses):
    """Filtrowanie wydatków po kategorii (wybór z listy)"""
    selected_month = choose_month(expenses)
    if not selected_month:
        return

    expenses = [e for e in expenses if e.get("month") == selected_month]
    categories = get_categories(expenses)

    if not categories:
        print("\nBrak kategorii.\n")
        return

    print("\nDostępne kategorie:")
    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat.capitalize()}")

    try:
        choice = int(input("Wybierz numer kategorii: "))
        selected_category = categories[choice - 1]
    except (ValueError, IndexError):
        print("\nNiepoprawny wybór.\n")
        return

    filtered = [e for e in expenses if e["category"] == selected_category]

    print(f"\nWydatki w kategorii '{selected_category.capitalize()}':")
    for e in filtered:
        print(f"- {e['name']} - {e['amount']} zł")
    print()

def show_category_summary(expenses):
    selected_month = choose_month(expenses)
    if not selected_month:
        return

    expenses = [e for e in expenses if e.get("month") == selected_month]
    categories = get_categories(expenses)

    if not categories:
        print("\nBrak kategorii.\n")
        return

    print("\nDostępne kategorie:")
    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat.capitalize()}")

    try:
        choice = int(input("Wybierz numer kategorii: "))
        selected_category = categories[choice - 1]
    except (ValueError, IndexError):
        print("Niepoprawny wybór.\n")
        return

    total = sum(e["amount"] for e in expenses if e["category"] == selected_category)

    print(f"\nSuma dla kategorii '{selected_category.capitalize()}': {total} zł\n")

def show_summary(expenses):
    selected_month = choose_month(expenses)
    if not selected_month:
        return

    total = sum(e["amount"] for e in expenses if e.get("month") == selected_month)

    print(f"\nSuma wydatków dla {selected_month}: {total} zł\n")

def get_categories(expenses):
    """Zwraca listę unikalnych kategorii"""
    return list(set(e["category"] for e in expenses))

def choose_category(expenses):
    categories = get_categories(expenses)

    if not categories:
        return input("Podaj nową kategorię: ").strip().lower()

    print("Wybierz kategorię lub wpisz nową:")
    for i, cat in enumerate(categories, 1):
        print(f"{i}. {cat.capitalize()}")

    choice = input("Numer lub nowa nazwa: ")

    if choice.isdigit():
        index = int(choice) - 1
        if 0 <= index < len(categories):
            return categories[index]

    return choice.strip().lower()

def delete_expense(expenses):
    """Usuwanie wydatku po numerze"""
    if not expenses:
        print("\nBrak wydatków do usunięcia.\n")
        return

    print("\nWybierz wydatek do usunięcia:")

    for i, e in enumerate(expenses, start=1):
        print(f"{i}. {e['name']} - {e['amount']} zł ({e['category'].capitalize()})")

    try:
        choice = int(input("Podaj numer do usunięcia: "))
        index = choice - 1

        if index < 0 or index >= len(expenses):
            print("\nNiepoprawny numer.\n")
            return

        removed = expenses.pop(index)
        save_expenses(expenses)

        print(f"Usunięto: {removed['name']} - {removed['amount']} zł\n")

    except ValueError:
        print("Podaj poprawny numer.\n")

def menu():
    expenses = load_expenses()

    while True:
        print("1. Dodaj wydatek")
        print("2. Pokaż wydatki")
        print("3. Pokaż sumę")
        print("4. Filtruj po kategorii")
        print("5. Suma dla kategorii")
        print("6. Pokaż wykres słupkowy dla kategorii")
        print("7. Pokaż wykres kołowy dla kategorii")
        print("8. Usuń wydatek")
        print("9. Wyjście")

        choice = input("Wybierz opcję: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            filter_by_category(expenses)
        elif choice == "5":
            show_category_summary(expenses)
        elif choice == "6":
            show_chart(expenses)
        elif choice == "7":
            show_pie_chart(expenses)
        elif choice == "8":
            delete_expense(expenses)
        elif choice == "9":
            print("\nKoniec programu.")
            break
        else:
            print("Niepoprawna opcja!")

if __name__ == "__main__":
    menu()