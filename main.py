# money = 0
# price = 100
# # + - * / ** // %
# money = int(input("сколько у тебя денег?\n"))
# count = (money // price)
# print(f"Вы мoжете себе позволить {count}")





# condition_result = True | False
# condition = 10 > 23
# print(condition)


#
# if money >= 100:
#     count = int(input("Сколько купить?\n"))
#
# if money >= count*price:
#     #money = money - count*print
#     money -= count * price
#     print(f"Вы купили {count} за {price*count}"
#           f"У вас осталось {money}")
# else:
#     print("У вас не хватка средств")
#
# age = 0
# age = int(input("Сколько тебе лет?\n"))
# if  7 > age > 3:
#     print("Ты совсем мелкий!")
# elif  18 > age >= 7:
#     print("Ты еще в школе!")
# else:
#      print("Ай молодец")

# n = 100
# while n != 1:
#     print(f"{n}\n")
#     n = n // 2
#     print(n)


# n = 8
# for n in range(1, 10):
#     print(f"8 * {n} = {8 * n}")
#
# def GetName():
#     inp = input("Ваше имя")
#     print(f"Привет {inp}")
# GetName()

# def print_name(name):
#     print(f"Привет, {name}\n")
#
# print_name("Фэшиар Драгоций")
# print_name("Маркус Ляхтич")
# print_name("Нортон Огнев старший")
# print_name("Василиса Огнева")
# print_name("Захарра Драгоций")
# print_name("Ник Лазарев")
# print_name("Маришка Резникова")

# def print_number(number1 , number2):
#    for i in range(number1 + 1, number2):
#        print(i)
#
# number1 = int(input("Задай число!\n"))
# number2 = int(input("Задай число!\n"))
#
# print_number(number1, number2)


# def chet_nechet(a1):
#
#     if (a1 % 2 ==0):
#         print(a1 ** 2)
#
#     else:
#         print(a1 ** 3)
# a1 = int(input("Дай число"))
#
# chet_nechet(a1)

# def number(a1,a2,a3):
#     if a1 > a2 > a3:
#         print(a1)
#     elif a2 > a1 > a3:
#         print(a2)
#     else:
#         print(a3)
#
# a1 = int(input("Задай число"))
# a2 = int(input("Задай число"))
# a3 = int(input("Задай число"))
# number(a1,a2,a3)


# numbers = [12,27,83,14,65,6,87,38,19]
# numbers.append(10)
# print(numbers)
# for i in numbers:
#     print(i)
# sum = 0
# num = [45,12,56,44]
# num.append(4)
# print(num[3])
# max = num[0]
# for i in num:
#    if max < i:
#     max = i
#
# print(max)

#

# grades = [5, 4, 3, 5, 2, 4, 3, 5]
# average = sum(grades)/len(grades)
# print("Средняя оценка:",average)
# bad = 0
# for i in grades:
#     if i < 4:
#         bad += 1
#         print("Плохие оценки:", bad)
# good = 0
# for i in grades:
#     if i > 3:
#         good += 1
#         print("Положительные оценки:", good)

# def add(a,b):
#   print(a+b)
#   return a + b
#
# add(5, 10)
# class Car:
#  name = ""
#  wheel = 4
#  speed = 100
#  volume = 9
#
#  def __init__(self, name, wheel, speed, volume):
#   self.name = name
#   if wheel <= 0:
#    self.wheel = 4
#   self.wheel = wheel
#   self.speed = speed
#   self.volume = volume
#
#  def move(self, time):
#   elapsed_time = 0
#   for i in range(0, time):
#    print(i)
#    if self.volume <= 0:
#     print(f"{self.name} empty volume")
#     break
#    elapsed_time += 1
#    self.volume -= 1
#   km = self.speed * elapsed_time
#   print(f"{self.name} km = {km}")
#
#
# khan = Car("SsangYong", 4, 240, 30)
# motocycle = Car("Ural", 3, 60, 6)
#
# cars = [khan, motocycle]
#
# for car in cars:
#  car.move(50)





# class Car:
#  name = ""
#  wheel = 4
#  speed = 100
#  volume = 9
#
#  def __init__(self, name, wheel, speed, volume):
#   self.name = name
#   if wheel <= 0:
#    self.wheel = 4
#   self.wheel = wheel
#   self.speed = speed
#   self.volume = volume
#
#  def move(self, time):
#   elapsed_time = 0
#   for i in range(0, time):
#    print(i)
#    if self.volume <= 0:
#     print(f"{self.name} empty volume")
#     break
#    elapsed_time += 1
#    self.volume -= 1
#   km = self.speed * elapsed_time
#   print(f"{self.name} km = {km}")
#
#
# khan = Car("SsangYong", 4, 240, 30)
# motocycle = Car("Ural", 3, 60, 6)
#
# cars = [khan, motocycle]
#
# for car in cars:
#  car.move(50)


# class Character:
#  name = ""
#  max_health = 100
#  health = 100
#  damage = 10
#
#  def __init__(self, name, max_health, damage):
#   self.name = name
#   self.max_health = max_health
#   self.health = max_health
#   self.damage = damage
#
#  def get_info(self):
#   print(f"{self.name},{self.health}/{self.max_health}")
#
#  def take_damage(self, character):
#   self.health -= character.damage
#   self.get_info()
#
#  def attack(self, character):
#   character.health -= self.damage
#   character.get_info()
#
#
# ch = Character("Фэш", 500, 50)
# ch2 = Character("Марк", 500, 40)
#
# ch.take_damage(ch2)
# ch.attack(ch2)


# class Greetings:
#
#  def formal(self):
#   print("Здравствуйте, как Ваше здоровье?")
#
#  def simple(self):
#   print("Привет")
#
#  @staticmethod
#  def nefor():
#   print("Салам че как")
#
# Greetings.nefor()
# # greet = Greetings()
# # greet.simple()


# class Book:
#  def __init__(self, name, author, year):
#   self.name = name
#   self.author = author
#   self.year = year
#
#  def show_info(self):
#    print(f"Имя: {self.name}/ Автор: {self.author}/ Год издания: {self.year}")
#
# book = Book("Часодеи", "Наталья Щерба", 2011)
#
# book.show_info()
#
#
# class Library:
#  books = []
#
#  def add_book(self, book):
#   self.books.append(book)
#
#  def print_shelf(self):
#   for book in self.books:
#    book.show_info()
#
#
#
# lib = Library()
# lib.add_book(Book("Часодеи","Наталья Щерба",2011))
# lib.add_book(Book("Канашибари","Ангелина и Вероника Шен",2011))
# lib.add_book(Book("Часодеи","Наталья Щерба",2011))
# lib.add_book(Book("Канашибари","Ангелина и Вероника Шен",2011))
#
#
# lib.print_shelf()






# class Vehicle:
#   def __init__(self, name,speed):
#     self.name = name
#     self.speed = speed
#
#   def move(self):
#     print("Движение прямо")
#
#
# class Car(Vehicle):
#  def __init__(self, name, speed, spedometr, gazoline):
#      super().__init__(name, speed)
#      self.spedometr = spedometr
#      self.gazoline = gazoline
#
#  def move(self):
#   print("Движется машина")
#
#
#
# class Horse(Vehicle):
#  def __init__(self, name, speed, gender):
#      super().__init__(name, speed)
#      self.gender = gender
#
#  def move(self):
#   print("Скачет лошадь")
#
# bmw = Car("X6", 150, 21000, 16)
# toyota = Car("Ypsum", 210, 150000, 21)
# pegas = Horse("Vegakulas", 65,"male")
#
# veh = [bmw, toyota, pegas]
# for v in veh:
#   v.move()


# class Person:
#  def __init__(self, name, age):
#   self.name = name
#   self.age = age
#  def get_info(self):
#   print(f"Человек {self.name}, {self.age} лет")
# p = Person("Феш",12)
# p.get_info()
#
#
# class Student(Person):
#  def __init__(self, name, well, speciality):
#      super().__init__(name, well)
#      self.speciality = speciality
#  def get_ifo(self):
#   print (f"Студент{self.name}, {self.well} курс,{self.speciality}")
#
# s = Student("Феш", 19, "программист")
# s.get_info()

# class Car:
#  def __init__(self, mark, model):
#   self.mark = mark
#   self.model = model
#  def display_info(self):
#   print(f"\Название {self.mark}/\n\Модель {self.model}/\n")
# car = Car("Toyota", "Camry")
# car.display_info()
#
#
# class ElectricCar(Car):
#  def __init__(self,mark,model,battery_size):
#   super().__init__(mark,model)
#   self.battery_size = battery_size
#  def  display_info(self):
#   print(f"\Название {self.mark}/\n\Модель {self.model}/\n\Батарея {self.battery_size}")
#
#
# elcar = ElectricCar("Toyota", "Camry", 20)
# elcar.display_info()



# class BankAccount:
#  def __init__(self, account_number, balance):
#   self.__account_number = account_number
#   self.__balance = balance
#  def deposit(self, value):
#   self.__balance += value
#   print(f"\Номер счета {self.__account_number}/\n\баланс {self.__balance}")
#  def withdraw(self, value):
#   if self.__balance < value:
#    print("Deneg net")
#    return
#   else :
#    self.__balance -= value
#    print(f"\Номер счета {self.__account_number}/\n\баланс {self.__balance}")
#
#
# class VipAccount(BankAccount):
#  def __init__(self, account_number, balance, bonus):
#   super().__init__(account_number,balance)
#   self.bonus = bonus
#
#
#  def deposit(self, value):
#   bonus = self.bonus * value
#   super().deposit(value+bonus)
#
#
#
#
# Vip = VipAccount(1648952615641, 10000, 0.10)
# Vip.deposit(10000)
# Vip.withdraw(1012)
# Vip.withdraw(1012)
# Vip.withdraw(1012)



# empty_list = []
# numbers = [1,2,3,4,5]
# fruits = ["apple","banana","cherry","apple"]
# fruits.append("orange")
# fruits.insert(2,"pineapple")
# fruits.remove("apple")
# fruits.pop(2)
#
# print(fruits)


# angrus = {
#   "apple":"яблоко",
#  "watermelon":"арбуз",
#  "banana":"банан"
# }
# print(angrus["apple"])
# print(angrus["banana"])
# import random
#
# nums = []
# for i in range(1000):
#  nums.append(random.randint(0,100))
#
# nums.sort()
# def binarySearch(lst,target):
#  left = 0
#  right = len(lst) - 1
#  i=0
#  while left <= right:
#   mid = (left + right) // 2
#
#   if lst[mid] == target:
#    return mid
#
#   if lst[mid] < target:
#    left = mid + 1
#
#   else:
#    right = mid - 1
#   i+=1
#   print(i)
#  return -1
#
# print(binarySearch(nums, 7))

# print("Type your age:")
# a = input()
#
# try:
#   a = int(a)
#   print(a / 2)
#
# except Exception as ex:
#  print(f"Не можна так делать, патамушта {ex}")
#
#
# print("Дальше")


# def add(list, index):
#     try:
#         return list[index]
#     except Exception as ex:
#         return f"{ex}, -1"
#
#
# print(add([3,5,1,7,34,9,100],4))


# try:
#     file = open("file.txt","w+", encoding="utf-8")
#
#     file.write("Имя фамилия")
#
#     lines = file.readlines()
#     for line in lines:
#         print(line.replace("\n",""))
#
#     file.close()
# except Exception as ex:
#     print(ex)







# import art
# from art import text2art
#
# Art=text2art("HELLO",font='block',chr_ignore=True)
# print(Art)
# art.tprint("HELLO WORLD!")

# class FileManager:
#     def __init__(self,filename):
#         try:
#             self.filename = open(filename, "w+", encoding="utf-8")
#
#         except:
#             print(f"Not found {filename}")
#
#
#     def readFile(self):
#         for line in self.filename.readlines():
#             print(line)
#
#     def whiteLine(self, line):
#         self.filename.whitelines(line)
#
# file = FileManager("file.txt")
# file.readFile()
# file.whiteLine("New Line")
# file.readFile()

# import pygame
# class Car:
#     def __init__(self,img, scaleX, scaleY, posX,  posY):
#         self.img = pygame.image.load(img)
#         self.scale = (scaleX,scaleY)
#         self.img = pygame.transform.scale(self.img,self.scale)
#         self.position = (posX,posY)
#
#     def draw(self,screen):
#         screen.blit(self.img,self.position)
#
# import random
#
# HEIGHT = 920
# WIDTH = 780
# pygame.init()
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# clock = pygame.time.Clock()
# running = True
# dt = 0
# pygame.display.set_caption("Fish game")
#
# image = pygame.image.load("care.png")
# image = pygame.transform.scale(image, (200, 200))
#
# rx = random.randint(0,100)
# PLAYER_POS = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 1.4)
# player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 1.4)
#
# cars = []
# SPAWN_TIME = 5
# timer = 0
#
#
# test = Car("care.png",180,180,WIDTH/2,HEIGHT/2)
# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#
#     screen.fill("white")
#     test.draw(screen)
#     screen.blit(image, player_pos)
#
#     timer -= dt
#     if timer <= 0 and len(cars) < 5:
#
#         while True:
#             car_x = random.randint(0, WIDTH)
#             car_y = random.randint(0, HEIGHT)
#
#             valid = True
#
#             for car in cars:
#                 dx = car_x - car.position[0]
#                 dy = car_y - car.position[1]
#
#                 distance = (dx ** 2 + dy ** 2) ** 0.5
#
#                 min_distance = max(car.scale) + 10
#
#                 if distance < min_distance:
#                     valid = False
#                     break
#
#             if valid:
#                 break
#
#         cars.append(Car("care.png", 180,180, car_x,car_y))
#
#     for car in cars:
#         car.draw(screen)
#
#
#
#     keys = pygame.key.get_pressed()
#     if keys[pygame.K_a]:
#         player_pos.x -= 500 * dt
#     if keys[pygame.K_d]:
#         player_pos.x += 500 * dt
#     if keys[pygame.K_ESCAPE]:
#         player_pos = PLAYER_POS
#
#     pygame.display.flip()
#
#     dt = clock.tick(60) / 1000
#
# pygame.quit()


import pygame
import random


class Car:
    def __init__(self, img, scaleX, scaleY, posX, posY):
        self.img = pygame.image.load(img)

        self.scale = (scaleX, scaleY)

        self.img = pygame.transform.scale(self.img, self.scale)

        self.position = [posX, posY]

        self.speed = random.randint(500, 800)

    def draw(self, screen):
        screen.blit(self.img, self.position)

    def move(self, dt):
        self.position[1] += self.speed * dt


HEIGHT = 920
WIDTH = 780

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()

running = True

dt = 0

pygame.display.set_caption("Car Game")

# ФОН ДОРОГИ
background = pygame.image.load("road.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# МАШИНА ИГРОКА
image = pygame.image.load("care.png")
image = pygame.transform.scale(image, (200, 200))

PLAYER_POS = pygame.Vector2(
    screen.get_width() / 2,
    screen.get_height() / 1.4
)

player_pos = pygame.Vector2(
    screen.get_width() / 2,
    screen.get_height() / 1.4
)

cars = []

SPAWN_TIME = 0.5
timer = 0

distance = 0

font = pygame.font.SysFont(None, 50)

game_over_font = pygame.font.SysFont(None, 120)

game_over = False

# ПОЛОСЫ ДОРОГИ
lanes = [80, 300, 520]


while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # ФОН
    screen.blit(background, (0, 0))

    if not game_over:

        # КИЛОМЕТРЫ
        distance += 3 * dt

        # СПАВН МАШИН
        timer -= dt

        if timer <= 0:

            timer = SPAWN_TIME

            car_x = random.choice(lanes)

            car_y = -200

            cars.append(
                Car("care.png", 180, 180, car_x, car_y)
            )

        # МАШИНЫ
        for car in cars:

            car.move(dt)

            car.draw(screen)

            # ХИТБОКСЫ
            player_rect = pygame.Rect(
                player_pos.x + 45,
                player_pos.y + 20,
                110,
                160
            )

            car_rect = pygame.Rect(
                car.position[0] + 45,
                car.position[1] + 20,
                90,
                160
            )

            # СТОЛКНОВЕНИЕ
            if player_rect.colliderect(car_rect):
                game_over = True

        # УДАЛЕНИЕ МАШИН
        cars = [
            car for car in cars
            if car.position[1] < HEIGHT + 200
        ]

        # ИГРОК
        screen.blit(image, player_pos)

        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            player_pos.x -= 600 * dt

        if keys[pygame.K_d]:
            player_pos.x += 600 * dt

        if keys[pygame.K_ESCAPE]:
            player_pos = PLAYER_POS

        # ОГРАНИЧЕНИЕ
        player_pos.x = max(
            0,
            min(player_pos.x, WIDTH - 200)
        )

        # КИЛОМЕТРЫ ТЕКСТ
        text = font.render(
            f"KM: {int(distance)}",
            True,
            "white"
        )

        screen.blit(text, (20, 20))

    else:

        # GAME OVER
        over_text = game_over_font.render(
            "GAME OVER",
            True,
            "red"
        )

        screen.blit(over_text, (70, HEIGHT / 2 - 50))

    pygame.display.flip()

    dt = clock.tick(60) / 1000

pygame.quit()














