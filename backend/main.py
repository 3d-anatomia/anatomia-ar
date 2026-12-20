import json

def load_models():
    with open("models.json", "r", encoding="utf-8") as file:
        models = json.load(file)

    return models

def show_models(models):
    print("Список анатомических моделей:")

    for model in models:
        print(f'\n{model["id"]}. {model["name"]}')
        print(f'Категория: {model["category"]}')
        print(f'Описание: {model["description"]}')

models = load_models()
show_models(models)