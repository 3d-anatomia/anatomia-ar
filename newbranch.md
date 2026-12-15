1. Войти в корневую папку проекта
2. Перед началом любой задачи выполнить в терминале


git switch main
git pull --ff-only
git switch -c feature/ABV-1-setup  (Номер задачи + краткое описание)


Выполнить задачу (VSCode)


3. Сохранить и отправить результат
git add .
git commit -m "ABV-1: краткое описание задачи"
git push -u origin feature/ABV-1-setup

4. Зайти в Git, cделать pull request