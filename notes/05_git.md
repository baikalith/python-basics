# Git что это и зачем нужен
git - это система контроля версий, нужен для объединения изменений какое либо программы над которой работает команда программистов, git делает и сохраняет "снимок" кода к которым потом можно вернуться чтобы удобно разрабатывать программу у каждого программиста есть своя ветка (branch)
Главная ветка называется main или master она как правило последняя работающая версия программы
для того чтобы добавить свой проект в git нужно написать несколько команд и установить git
вот актуальная ссылка на момент 9.12.2026 ссылка на документацию git с актуальными ссылками на актуальные версии git для windows https://git-scm.com/install/windows. Обычно это версия Git for Windows/x64 Setup.
после этого
```powershell
git --version
```
Какое имя и email Git ставит на каждый коммит
```powershell
git config --global user.name
git config --global user.email
```
Если команды ничего не выведут, задать: git config --global user.name "ник"

## Скрытие реального email
На github settings -> emails -> keep my email addresses private тумблер на **on**
после этого email должен стать вида "цифры+ВашНик@users.noreply.github.com"
после этого обязательно
```powershell
git config --global user.email "тот_адрес" 
```
## Добавление проекта в git
1. Создаем .gitignore в корне проекта чтобы он действовал на всю папку и пишем имена файлов которые не должны попасть на git это обычно автоматические созданные файлы например файлы python и vscode например я добавил в .gitignore "__pycache__/" еще мы в исключение добавляем секретные файлы по типу .env и файлы где есть пароли от базы данных и тп
2. в командной строке пишем в папке которую хотим добавить в git
```powershell
PS C:\dev\Learning> git init
```
этой командой мы подготавливаем проект к добавлению в git
3. проверяем статус нашего проекта
```powershell
PS C:\dev\Learning> git status
```
должен писать On branch main, No commits yet, Untracked files(это означает что файлы еще не добавлены)
4. Добавляем файлы (В корзину) точка означет добавить все файлы которые находятся в конкретной папке
```powershell
PS C:\dev\Learning> git add .
```
5. Теперь проверяем статус
```powershell
PS C:\dev\Learning> git status
```
видим Changes to be committed что означает что файлы готовы к коммиту
6. Делаем коммит (Пробиваем чек) -m означает message в ковычках пишем имя коммита
```powershell
PS C:\dev\Learning> git commit -m "Initial commit"
```
Название выбираем на основе изменения в проекте в повилительной форме на английском языке
например:
- Add errors cheat sheet: добавить (add) шпаргалку (cheat sheet) про ошибки (errors)
- Fix range bug in empty_range.py: исправить (fix) баг с range в empty_range.py
- Initial commit: начальный (initial) коммит
7. Смотрим лог: кто сделал коммит и когда
```powershell
PS C:\dev\Learning> git log
```
мой вывод был
Author: baikalith <242087181+baikalith@users.noreply.github.com>
Date:   Wed Dec 9 14:20:33 2026 +0800
8. Создаем репозиторий на GitHub
На главной вверху нажимаем **+** -> new repository вводим понятное имя, описание( по желанию)
для своего проекта я выставил настройки public  потому что это партфолию которое должен видеть каждый, остальные настройки я не трогал -> create repository нас встречает страничка с двумя блоками, 1 блок **create a new repository** нам не нужен мы его сделали на шагах выше нам нужно положить проект на Github это  2 блок **push an existing repository**
разбор команд из 2 блока:
```powershell
git remote add origin <ссылка>
```
Запомнить адресс на GitHub под коротким имененм origin(Источник). Remote(Удалённый) значит копия находиться не локально, а на github.
```powershell
git branch -M main
```
git branch -M main: назвать ветку main. у меня она уже main это команда это просто подстраховка
```powershell
git push -u origin main
```
Отправить ветку main на origin. -u запоминает связку, и дальше хватит просто git push
Команды будут на страницы github после создания проекта, их можно просто скопировать ссылка там уже вставлена

Получается так выглядит работа Git: "Добавили в корзину(git add .)" "Пробили чек(git commit -m ""), "Отправляем копию чека на GitHub(git push)
