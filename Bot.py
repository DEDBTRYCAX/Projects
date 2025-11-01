import random
print("Привет, я бот который поможет тебе с чем либо!")

function_list = ["1. Подобрать музыку", "2. Подобрать фильм", "3. Загадать загадку", "4. Пройти тест", "5. Решить пример", "6. Сгенерировать число", "7. Стоп"]
janr_list = ["1. Реп", "2. Рок", "3. Шансон", "4. Электромузыка", "5. Хип-Хоп"]
rep_ispol_list = ["1. Тимати", "2. Баста", "3. Гуф"]
rok_ispol_list = ["1. Ария", "2. Сектор газа", "3. Ленинград"]
shanson_ispol_list = ["1. Михаил Круг", "2. Бутырка", "3. Михаил Шуфутинский"]
electromisica_ispol_list = ["1. Dabro", "2. Tangermusic", "3. HightHawk22"]
hiphop_ispol_list = ["1. АК-47", "2. MiyaGi & Эндшпиль", "3. Little Big"]
film_janr_list = ["1. Хоррор", "2. Комедия", "3. Драма", "4. Романтика.", "5. Фантастика"]
riddle = ["Что может пройти через стекло, не разбив его?", "Неживое, но может расти. Не дышит, но нуждается в воздухе. Что это?", "Что теряет голову утром, но получает обратно ночью?", ]
primer_list = ["* - умножить", "/ - делить", "+ - прибавить", "- вычесть"]




print("Как тебя зовут?")
name = str(input("Твоё имя: "))
print("Привет,", name, "смотри что я могу!")
for i in function_list:
	print(i)
answer_function = input("Что мне сделать(Можно цифру):")


if answer_function == "1":
	print("Сейчас я помогу тебе подобрать музыку!")
	print("Какой жанр музыки ты предпочитаешь?")
	for k in janr_list:
		print(k)
	answer_janr =input("Жанр(Можно цифру):")
	if answer_janr == "1":
		print("Хорошо давай подберём реп")
		print("Какого исполнителя репа ты предпочитаешь?")
		for p in rep_ispol_list:
			print(p)
		rep_ispol_input = input("Исполнитель(Можно цифру):")
		if rep_ispol_input == "1":
			print("Я готов предложить тебе песню: Тимати - Не сходи с ума")
			exit()
		elif rep_ispol_input == "2":
			print("Я готов предложить тебе песню: Баста - Моя Игра")
			exit()
		elif rep_ispol_input == "3":
			print("Я готов предложить тебе песню: Guf - Письмо домой")
			exit()
		else:
			print("Что-то пошло не так!")
	if answer_janr == "2":
		print("Окей, давай я помогу тебе подобрать рок")
		print("Какого исполнителя рока ты предпочитаешь?")
		for h in rok_ispol_list:
			print(h)
		rok_ispol_input = input("Исполнитель рока(Можно цифру):")
		if rok_ispol_input == "1":
			print("Я готов предложить тебе песню: Ария - Штиль")
			exit()
		elif rok_ispol_input == "2":
			print("Я готов предложить тебе песню: Сектор газа -Лирика")
			exit()
		elif rok_ispol_input == "3":
			print("Я готов предложить тебе песню: Ленинград - Свобода")
			exit()
		else:
			print("Что-то пошло не так!")
		exit()
	if answer_janr == "3":
		print("Окей, давай я помогу тебе подобрать Шансон")
		print("Какого исполнителя шансона ты предпочитаешь?")
		for hf in shanson_ispol_list:
			print(hf)
		shanson_ispol_input = input("Исполнитель шансона(Можно цифру):")
		if shanson_ispol_list == "1":
			print("Я готов предложить тебе песню: Михаил круг - Кольщик")
			exit()
		elif shanson_ispol_input == "2":
			print("Я готов предложить тебе песню: Бутырка - А для вас я никто")
			exit()
		elif shanson_ispol_input == "3":
			print("Я готов предложить тебе песню: Михаил Шуфутинский - Душа болит")
			exit()
		else:
			print("Что-то пошло не так!")
	if answer_janr == "4":
		print("Электромузыка, круто! Я тебе помогу")
		print("Какого исполнителя электромузыки будешь слушать?")
		for e in electromisica_ispol_list:
			print(e)
		electromisica_ispol_input = input("Напиши исполнителя электромузыки(Можно цифру):")
		if electromisica_ispol_input == "1":
			print("Я готов предложить тебе песню: Dabro - Юность")
			exit()
		elif electromisica_ispol_input == "2":
			print("Я готов предложить тебе песню: Tangermusic - Bike")
			exit()
		elif electromisica_ispol_input == "3":
			print("Я готов предложить тебе песню: HightHawk22 - Limbo")
			exit()
		else:
			print("Что-то пошло не так!")

	if answer_janr == "5":
		print("Я помогу тебе подобрать хип-хоп!")
		print("Какого исполнителя хип-хопа будешь слушать?")
		for c in hiphop_ispol_list:
			print(c)
		hiphop_ispol_input = input("Напиши исполнителя хип-хопа(Можно цифру):")
		if hiphop_ispol_input == "1":
			print("Я готов предложить тебе песню: АК 47 - Апокалипсис")
			exit()
		elif hiphop_ispol_input == "2":
			print("Я готов предложить тебе песню: MiyaGi & Эндшпиль - Бада бум")
			exit()
		elif hiphop_ispol_input == "3":
			print("Я готов предложить тебе песню: Little Big - UNO")
			exit()
		else:
			print("Что-то пошло не так!")

elif answer_function == "2":
	print("Окей, я помогу тебе подобрать фильм")
	print("Выбери жанр фильма:")
	for f in film_janr_list:
		print(f)
	film_janr_input = input("Жанр фильма(Можно цифру):")
	if film_janr_input == "1":
		print("Я могу предложить тебе фильм: Мег: Монстр глубины")
	elif film_janr_input == "2":
		print("Я могу предложить тебе фильм: Полтора шпиона")
	elif film_janr_input == "3":
		print("Я могу предложить тебе фильм: Прорваться в НБА")
	elif film_janr_input == "4":
		print("Я могу предложить тебе фильм: Наша вина")
	elif film_janr_input == "5":
		print("Я могу предложить тебе фильм: Трон: Арес")
if answer_function == "3":
	print("Хорошо сейчас я тебе задам загадку!")
	numriddle = random.randint(0, 2)
	choosed_riddle = riddle[numriddle]
	print(choosed_riddle)
	answerriddle = input("Твой ответ:")
	answerriddle.lower()
	if numriddle == 0:
		if answerriddle == "свет":
			print("Верно, это стекло")
		else:
			print("Что-то пошло не так!")
	elif numriddle == 1:
		if answerriddle == "огонь":
			print("Верно, это огонь")
		else:
			print("Что-то пошло не так!")
	elif numriddle == 2:
		if answerriddle == "подушка":
			print("Верно, это подушка")
		else:
			("Что-то пошло не так!")
	else:
		print("Что-то пошло не так")
if answer_function == "4":
	print("Хорошо, сейчас пройдём тест который будет состоять из 5 вопросов по Python!")
	score = 0
	print("Вопрос 1. Есть ли команда def в Python?")
	answer1 = str(input("Твой ответ(Да/Нет):"))
	answer1.lower()
	if answer1 == "да":
		score += 1
		print("Правильно, идём дальше!")
	else:
		print("Неправильно")
	print("Вопрос 2. Можно ли в переменной хранить числа?")
	answer2 = str(input("Твой ответ(Да/Нет"))
	answer2.lower()
	if answer2 == "да":
		score += 1
		print("Верно, продолжим!")
	else:
		print("Неверно")
	print("Вопрос 3. Можно ли писать код в Python на руском?")
	answer3 = str(input("Твой ответ(Да/Нет):"))
	answer3.lower()
	if answer3 == "нет":
		score += 1
		print("Правильный ответ, дальше!")
	else:
		print("Неправильный ответ")
	print("Вопрос 4. Можно ли создать бесконечный цикл")
	answer4 = str(input("Твой ответ(Да/Нет):"))
	answer4.lower()
	if answer4 == "да":
		score += 1
		print("Правильно, дальше!")
	else:
		print("Неправильно")
	print("Вопрос 5. Можно ли закоментировать текст в Python?")
	answer5 = str(input("Твой ответ(Да/Нет):"))
	answer5.lower()
	if answer5 == "да":
		score += 1
		print("Решено!")
	else:
		print("Нерешено")
	print("Тест закончен!")
	print("Твои баллы:", score)
	print("Твои ответы:")
	print("Вопрос 1:", answer1)
	print("Вопрос 2:", answer2)
	print("Вопрос 3:", answer3)
	print("Вопрос 4:", answer4)
	print("Вопрос 5:", answer5)
	print("Правильные ответы:")
	if score == 5:
		print("У тебя все задания поавильные!")
	else:
		print("Вопрос 1: Да")
		print("Вопрос 2: Да")
		print("Вопрос 3: Нет")
		print("Вопрос 4: Да")
		print("Вопрос 5: Да")
		exit()
elif answer_function == "5":
	print("Я помогу тебе решить пример!")
	print("Решение будет целочисленое(65/9) или дробное(67.9)?")
	deistvie = int(input("Вид решения(1 - целое, 2 - дробное): "))
	if deistvie == 1:
		num1celoe = int(input("Первое целое число:"))
		num2celoe = int(input("Второе целое число:"))
		print("Выбери действие:")
		for d in primer_list:
			print(d)
		celoedei = str(input("Действие(*,/,+,-):"))
		if celoedei == "*":
			print(num1celoe * num2celoe)
			exit()
		elif celoedei == "/":
			print(num1celoe / num2celoe)
			exit()
		elif celoedei == "+":
			print(num1celoe + num2celoe)
			exit()
		elif celoedei == "-":
			print(num1celoe - num2celoe)
			exit()
	elif deistvie == 2:
		num1drob = float(input("Первое дробное число:"))
		num2drob = float(input("Второе дробное число:"))
		print("Выбери действие:")
		for b in primer_list:
			print(b)
		drobdei = str(input("Действие:"))
		if drobdei == "*":
			print(num1drob * num2drob)
			exit()
		elif drobdei == "/":
			print(num1drob / num2drob)
			exit()
		elif drobdei == "+":
			print(num1drob + num2drob)
			exit()
		elif drobdei == "-":
			print(num1drob - num2drob)
			exit()
		else:
			print("Что-то пошло не так!")
elif answer_function == "6":
	print("Сейчас я сгенерирую рандомное число!")
	numrandom1 = int(input("Минимальное число: "))
	numrandom2 = int(input("Максимальное число"))
	randomnumber = random.randint(numrandom1, numrandom2)
	print(randomnumber)
	exit()
elif answer_function == "7":
	exit()
else:
	print("Что-то пошло не так!")