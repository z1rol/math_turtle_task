import math
import turtle

# Настройка экрана
screen = turtle.Screen()
screen.title("Единичная окружность: треугольник sin и cos")
screen.setup(600, 600)
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)  # Максимальная скорость
t.hideturtle() # Скрываем саму черепашку

# Функция для перевода градусов в радианы
def rad(deg):
    return deg * math.pi / 180

# --- 1. Рисуем оси координат ---
t.pencolor("black")
t.pensize(1)
t.penup()
t.goto(-250, 0)
t.pendown()
t.goto(250, 0)
t.penup()
t.goto(0, -250)
t.pendown()
t.goto(0, 250)

# --- 2. Рисуем единичную окружность ---
t.penup()
t.goto(0, -200)
t.pendown()
t.circle(200)

# --- 3. Задаем угол и координаты ---
angle_deg = 45
angle_rad = rad(angle_deg)

# Радиус окружности
R = 200
x = R * math.cos(angle_rad)
y = R * math.sin(angle_rad)

# --- 4. Рисуем треугольник ---
t.penup()
t.goto(0, 0)         # Начинаем из центра
t.pendown()
t.goto(x, y)         # Гипотенуза (радиус)
t.goto(x, 0)         # Катет cos (вниз)
t.goto(0, 0)         # Катет sin (обратно в центр)

# --- 5. Подписи sin и cos ---
# Подпись cos (под нижним катетом)
t.penup()
t.goto(x / 2, -20)
t.pencolor("black")
t.write("cos", align="center", font=("Arial", 14, "bold"))

# Подпись sin (слева от вертикального катета)
t.goto(-25, y / 2)
t.write("sin", align="center", font=("Arial", 14, "bold"))

# Подпись угла (возле вершины)
t.goto(x + 15, y + 5)
t.write(f"{angle_deg}°", font=("Arial", 12, "normal"))

screen.mainloop()