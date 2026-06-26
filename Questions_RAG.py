# questions.py
QUESTIONS = [
    # =============================================
    # 1-8: FACTUAL (прямые факты из одного документа)
    # =============================================
    {
        "id": 1,
        "question": "How much total revenue did Apple report in fiscal year 2023?",
        "type": "factual",
        "expected": "383.3 billion USD"
    },
    {
        "id": 2,
        "question": "What was Microsoft's operating income in fiscal year 2023?",
        "type": "factual",
        "expected": "~88.5 billion USD"
    },
    {
        "id": 3,
        "question": "How many vehicles did Tesla deliver in 2023?",
        "type": "factual",
        "expected": "~1.8 million"
    },
    {
        "id": 4,
        "question": "What is Alphabet's primary source of revenue according to their 2023 annual report?",
        "type": "factual",
        "expected": "Advertising/Google Search"
    },
    {
        "id": 5,
        "question": "What was NVIDIA's total revenue in fiscal year 2023?",
        "type": "factual",
        "expected": "~26.9 billion USD"
    },
    {
        "id": 6,
        "question": "What was Apple's gross margin percentage in 2023?",
        "type": "factual",
        "expected": "~44%"
    },
    {
        "id": 7,
        "question": "How many employees does Microsoft have as of 2023?",
        "type": "factual",
        "expected": "~221,000"
    },
    {
        "id": 8,
        "question": "What was Tesla's net income in 2023?",
        "type": "factual",
        "expected": "~15 billion USD"
    },
    
    # =============================================
    # 9-15: MULTI-HOP (нужно соединить информацию из 2+ документов)
    # =============================================
    {
        "id": 9,
        "question": "Which company had higher R&D spending as percentage of revenue: Tesla or Microsoft?",
        "type": "multi-hop",
        "expected": "Microsoft (~12%) vs Tesla (~4%)"
    },
    {
        "id": 10,
        "question": "Compare the debt-to-equity ratios of Apple and NVIDIA.",
        "type": "multi-hop",
        "expected": "Apple ~1.5 vs NVIDIA ~0.4"
    },
    {
        "id": 11,
        "question": "Which company invested more in AI: Microsoft or Alphabet according to their annual reports?",
        "type": "multi-hop",
        "expected": "Microsoft (~$30B) vs Alphabet (~$20B)"
    },
    {
        "id": 12,
        "question": "How do the revenue growth rates compare between NVIDIA and Tesla in 2023?",
        "type": "multi-hop",
        "expected": "NVIDIA had higher growth (~100%) vs Tesla (~19%)"
    },
    {
        "id": 13,
        "question": "Which company has the highest revenue per employee among all five companies?",
        "type": "multi-hop",
        "expected": "Apple (~$2.4M) or NVIDIA (~$2.0M)"
    },
    {
        "id": 14,
        "question": "Compare the operating margins of NVIDIA and Apple.",
        "type": "multi-hop",
        "expected": "NVIDIA (~50%) vs Apple (~30%)"
    },
    {
        "id": 15,
        "question": "Which company had the largest year-over-year revenue growth among all five?",
        "type": "multi-hop",
        "expected": "NVIDIA (~100% growth) due to AI boom"
    },
    
    # =============================================
    # 16-20: SYNTHESIS (обобщение из всех документов)
    # =============================================
    {
        "id": 16,
        "question": "What are the common risk factors mentioned across all five annual reports?",
        "type": "synthesis",
        "expected": "Economic uncertainty, competition, supply chain disruptions, cybersecurity threats"
    },
    {
        "id": 17,
        "question": "How are the five companies approaching artificial intelligence based on their annual reports?",
        "type": "synthesis",
        "expected": "All investing heavily; NVIDIA provides hardware, Microsoft/Google lead in AI services, Apple/Tesla integrate into products"
    },
    {
        "id": 18,
        "question": "Compare the geographic revenue distribution across all five companies.",
        "type": "synthesis",
        "expected": "US dominates; Europe is second; Asia/Pacific growing for all companies"
    },
    {
        "id": 19,
        "question": "What are the main sustainability initiatives mentioned across all five annual reports?",
        "type": "synthesis",
        "expected": "Carbon neutrality, renewable energy adoption, supply chain ethics, ESG reporting"
    },
    {
        "id": 20,
        "question": "What are the key differences in capital allocation strategies among the five companies?",
        "type": "synthesis",
        "expected": "Apple/Microsoft favor buybacks and dividends; NVIDIA reinvests heavily in R&D; Amazon/Tesla reinvest in growth"
    },
]