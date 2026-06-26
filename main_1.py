 # main.py
import os
from langchain_community.document_loaders import PyPDFLoader
from EXP_1 import run_all_experiments

# ===== ЗАГРУЗКА 5 PDF =====
pdf_files = [
    r"C:\Users\ASUS\Desktop\RAG_PROJECT_1206\data\Apple_2023.pdf",
    r"C:\Users\ASUS\Desktop\RAG_PROJECT_1206\data\Microsoft_2023.pdf",
    r"C:\Users\ASUS\Desktop\RAG_PROJECT_1206\data\Tesla_2023.pdf",
    r"C:\Users\ASUS\Desktop\RAG_PROJECT_1206\data\Alphabet_2023.pdf",
    r"C:\Users\ASUS\Desktop\RAG_PROJECT_1206\data\Nvidia_2023.pdf",
]

print("ЗАГРУЗКА ДОКУМЕНТОВ...")
documents = []
for pdf in pdf_files:
    try:
        loader = PyPDFLoader(pdf)
        docs = loader.load()
        documents.extend(docs)
        print(f"{os.path.basename(pdf)}: {len(docs)} страниц")
    except Exception as e:
        print(f"Ошибка: {e}")

print(f"\n=== Всего: {len(documents)} страниц\n")

# ===== ЗАПУСК ЭКСПЕРИМЕНТОВ =====
print("ЗАПУСК 5 ЭКСПЕРИМЕНТОВ")
run_all_experiments(documents)
print("\n ГОТОВО! Все результаты сохранены.")