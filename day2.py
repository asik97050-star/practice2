# Айнымалылар және мәліметтер типтері
name = "Albina"
age = 18
height = 1.70
student = True

print("Аты:", name)
print("Жасы:", age)
print("Бойы:", height)
print("Студент:", student)

# Жұп немесе тақ сан анықтау
num = int(input("Сан енгізіңіз: "))

if num % 2 == 0:
    print("Сан жұп")
else:
    print("Сан тақ")

# for циклі
print("\nfor циклі:")
for i in range(1, 6):
    print(i)

# while циклі
print("\nwhile циклі:")
count = 1
while count <= 5:
    print(count)
    count += 1

# Қарапайым калькулятор
a = int(input("\nБірінші санды енгізіңіз: "))
b = int(input("Екінші санды енгізіңіз: "))

print("Қосу:", a + b)
print("Азайту:", a - b)
print("Көбейту:", a * b)

if b != 0:
    print("Бөлу:", a / b)
else:
    print("Нөлге бөлуге болмайды")