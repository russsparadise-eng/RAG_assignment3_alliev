# evaluate.py
import json
import os

# 1. Находим все файлы с результатами
result_files = [f for f in os.listdir() if f.startswith("results_") and f.endswith(".json")]

if not result_files:
    print("Нет результатов! Запустите главный файл")
    exit()

all_scores = {}

# 2. Для каждого файла с результатами
for file in result_files:
    config_name = file.replace("results_", "").replace(".json", "")
    print(f"\n{'='*60}")
    print(f"ОЦЕНКА: {config_name}")
    print('='*60)
    
    # 3. Читаем JSON с ответами
    with open(file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    scores = {}
    
    # 4. Для каждого вопроса просим пользователя поставить оценку
    for item in data:
        print(f"\nQ{item['question_id']}: {item['question']}")
        print(f"Ответ: {item['answer'][:200]}...")
        score = input("Оценка (0-3): ")
        scores[item['question_id']] = int(score)
    all_scores[config_name] = scores

# 5. Сохраняем все оценки
with open("evaluation_scores.json", "w", encoding="utf-8") as f:
    json.dump(all_scores, f, indent=2)

# 6. Считаем и показываем средние оценки
print("\nСРЕДНИЕ ОЦЕНКИ ПО КОНФИГУРАЦИЯМ:")
print("=" * 60)
for config, scores in all_scores.items():
    avg = sum(scores.values()) / len(scores)
    print(f"{config}: {avg:.2f}/3.0")