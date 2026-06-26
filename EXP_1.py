# run_experiments.py
import json
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaLLM
from Utils_RAG import chunk_fixed, chunk_semantic, search_similarity, search_mmr, rerank_documents
from Questions_RAG import QUESTIONS

def run_experiment(documents, chunk_strategy, search_config, rerank=False, experiment_name="unnamed"):
    print(f"\n {experiment_name}")
    
    # Чанкинг
    if chunk_strategy == "fixed":
        chunks = chunk_fixed(documents)
    else:
        chunks = chunk_semantic(documents)
    print(f"   {len(chunks)} чанков")
    
    # Индексация
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vector_db = FAISS.from_documents(chunks, embeddings)
    
    # Модель
    llm = OllamaLLM(model="llama3.2", temperature=0.1, num_predict=512)
    
    # Вопросы
    results = []
    for q in QUESTIONS:
        # Поиск
        if search_config["type"] == "similarity":
            docs = search_similarity(vector_db, q["question"], k=search_config["k"])
        else:
            docs = search_mmr(vector_db, q["question"], k=search_config["k"])
        
        # Re-rank
        if rerank:
            docs = rerank_documents(q["question"], docs, top_k=3)
        
        # Генерация
        context = "\n\n".join([doc.page_content[:500] for doc in docs[:3]])
        prompt = f"""Answer only from context. If not in context, say "I don't know".

Context:
{context}

Question: {q['question']}
Answer:"""
        
        answer = llm.invoke(prompt)
        
        results.append({
            "question_id": q["id"],
            "question": q["question"],
            "type": q["type"],
            "answer": answer.strip()
        })
    
    return results

def run_all_experiments(documents):
    configs = [
        {"name": "Baseline_Fixed_Cosine_k3", "chunk": "fixed", "search": {"type": "similarity", "k": 3}, "rerank": False},
        {"name": "Fixed_MMR_k5", "chunk": "fixed", "search": {"type": "mmr", "k": 5}, "rerank": False},
        {"name": "Semantic_Cosine_k3", "chunk": "semantic", "search": {"type": "similarity", "k": 3}, "rerank": False},
        {"name": "Semantic_MMR_k5", "chunk": "semantic", "search": {"type": "mmr", "k": 5}, "rerank": False},
        {"name": "IMPROVED_Fixed_Cosine_k10_Rerank", "chunk": "fixed", "search": {"type": "similarity", "k": 10}, "rerank": True},
    ]
    
    for config in configs:
        results = run_experiment(documents, config["chunk"], config["search"], config["rerank"], config["name"])
        with open(f"results_{config['name']}.json", "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"Сохранено: results_{config['name']}.json")