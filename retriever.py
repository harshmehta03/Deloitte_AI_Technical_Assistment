from knowledge_base import knowledge_base
from utils import preprocess, similarity_score

def retrieve_answer(question):

    question = preprocess(question)

    best_score = 0
    best_answer = None

    for topic, answer in knowledge_base.items():

        score = similarity_score(question, topic)

        if score > best_score:
            best_score = score
            best_answer = answer

    if best_answer:
        return best_answer

    return "Sorry, I couldn't find an answer."