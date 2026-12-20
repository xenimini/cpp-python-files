import subprocess
import os

# Папка, где лежит exe
exe_dir = r"C:\Users\antik\Downloads\SQL_Project_V\FileProcessor\x64\Debug"
exe_path = os.path.join(exe_dir, "FileProcessor.exe")

tasks = [5, 12, -3, 100, 7]

# 1. Пишем задания в ту же папку, где exe
tasks_file = os.path.join(exe_dir, "tasks.txt")
with open(tasks_file, "w", encoding="utf-8") as f:
    for t in tasks:
        f.write(f"{t}\n")

print("Задания записаны в tasks.txt")

# 2. Запускаем C++ (рабочая папка = папка с exe)
subprocess.run([exe_path], cwd=exe_dir, check=True)
print("C++ обработал файл")

# 3. Читаем ответы
answers_file = os.path.join(exe_dir, "answers.txt")
with open(answers_file, "r", encoding="utf-8") as f:
    answers = [line.strip() for line in f if line.strip()]

print("\nРезультат:")
for task, answer in zip(tasks, answers):
    expected = task * task
    match = (str(expected) == answer)
    print(f"Задание: {task} → C++: {answer} | Python: {expected} | {'OK' if match else 'FAIL'}")

print(f"\nВсего заданий: {len(tasks)}")
print(f"Ответов получено: {len(answers)}")