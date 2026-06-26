# rag_utils.py
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings
from sentence_transformers import CrossEncoder

# ===== 1. ДВЕ СТРАТЕГИИ ЧАНКИНГА / TWO CHUNKING STRATEGIES=====

def chunk_fixed(documents, chunk_size=500, overlap=50):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=["\n\n", "\n", ".", " ", ""]
    )
    return splitter.split_documents(documents)

def chunk_semantic(documents):
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    splitter = SemanticChunker(
        embeddings=embeddings,
        breakpoint_threshold_type="percentile",
        breakpoint_threshold_amount=95
    )
    return splitter.split_documents(documents)

# ===== 2. ДВЕ КОНФИГУРАЦИИ ПОИСКА / TWO SEARCH CONFIG =====

def search_similarity(vector_db, query, k=3):
    return vector_db.similarity_search(query, k=k)

def search_mmr(vector_db, query, k=5, fetch_k=20):
    return vector_db.max_marginal_relevance_search(
        query,
        k=k,
        fetch_k=fetch_k,
        lambda_mult=0.5
    )

# ===== 3. УЛУЧШЕНИЕ: CROSS-ENCODER / CROSS-ENCODER IMPROVE =====

def rerank_documents(query, documents, top_k=3):
    if not documents:
        return []
    encoder = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')
    pairs = [[query, doc.page_content] for doc in documents]
    scores = encoder.predict(pairs)
    scored = sorted(zip(documents, scores), key=lambda x: x[1], reverse=True)
    return [doc for doc, _ in scored[:top_k]]