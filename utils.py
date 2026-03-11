def preprocess(text):
    text = text.lower().strip()
    return text


def similarity_score(question, topic):

    q_words = set(question.split())
    t_words = set(topic.split())
    common = q_words.intersection(t_words)
    score = len(common)
    return score