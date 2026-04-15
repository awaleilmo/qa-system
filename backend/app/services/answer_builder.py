from typing import List, Dict

class AnswerBuilder:
    @staticmethod
    def construct_answer(query: str, relevant_chunks: List[Dict]) -> str:
        if not relevant_chunks:
            return {
                "query": query,
                "answer": "I'm sorry, I couldn't find any relevant information in the uploaded documents to answer your question.",
                "sources": []
            }
        
        context_parts = []
        sources = set()

        for chunk in relevant_chunks:
            context_parts.append(chunk['content'])
            sources.add(chunk['filename'])
        
        main_answer = " ".join(context_parts[:2])

        return {
            "query": query,
            "answer": f"Based on the documents provided: {main_answer}",
            "sources": list(sources),
            "relevance_score": relevant_chunks[0]["score"]
        }