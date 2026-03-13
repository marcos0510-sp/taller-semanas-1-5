students = []

for i in range(5):
    while True:
        name = input(f"Nombre del estudiante {i+1}: ")
        try:
            age = int(input(f"Edad del estudiante {i+1}: "))
            grade = float(input(f"Calificación del estudiante {i+1}: "))
            if 5 <= age <= 100 and 0 <= grade <= 5:
                students.append({'name': name, 'age': age, 'grade': grade})
                break
            else:
                print("Datos inválidos. La edad debe estar entre 5 y 100, y la calificación entre 0 y 5. Intenta de nuevo.")
        except ValueError:
            print("Entrada inválida. Por favor, ingresa números válidos para edad y calificación.")

# Encontrar el estudiante con la mayor calificación
max_student = max(students, key=lambda x: x['grade'])

# Encontrar el estudiante con la menor calificación
min_student = min(students, key=lambda x: x['grade'])

# Calcular el promedio
average = sum(s['grade'] for s in students) / 5

print(f"\nEstudiante con la mayor calificación: {max_student['name']} ({max_student['grade']})")
print(f"Estudiante con la calificación más baja: {min_student['name']} ({min_student['grade']})")
print(f"Calificación promedio de todos: {average:.2f}")
