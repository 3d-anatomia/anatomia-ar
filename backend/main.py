import json


# Загрузка моделей из JSON-файла
def load_models():
    with open("models.json", "r", encoding="utf-8") as file:
        models = json.load(file)

    return models


# Вывод информации об одной модели
def show_model(model):
    print(f'\nНазвание: {model["name"]}')
    print(f'Категория: {model["category"]}')
    print(f'Описание: {model["description"]}')
    print("-" * 50)


# Вывод списка всех моделей
def show_models(models):
    print("\nСПИСОК АНАТОМИЧЕСКИХ МОДЕЛЕЙ")
    print("=" * 50)

    for model in models:
        show_model(model)


# Поиск модели по названию
def search_by_name(models, name):
    found = False

    for model in models:
        if name.lower() in model["name"].lower():
            show_model(model)
            found = True

    if not found:
        print("Модель не найдена")


# Поиск моделей по категории
def search_by_category(models, category):
    found = False

    for model in models:
        if category.lower() in model["category"].lower():
            show_model(model)
            found = True

    if not found:
        print("Модели данной категории не найдены")


# Главная функция программы
def main():
    models = load_models()

    print("\nДобро пожаловать в каталог анатомических моделей!")

    show_models(models)

    print("\nВЫБЕРИТЕ ДЕЙСТВИЕ:")
    print("1. Найти модель по названию")
    print("2. Найти модель по категории")

    choice = input("\nВаш выбор: ")

    if choice == "1":
        name = input("Введите название модели: ")
        search_by_name(models, name)

    elif choice == "2":
        category = input("Введите категорию: ")
        search_by_category(models, category)

    else:
        print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()