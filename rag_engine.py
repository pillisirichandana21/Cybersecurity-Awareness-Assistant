
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from knowledge_base import knowledge_base


# Prepare cybersecurity documents
documents = [item["content"] for item in knowledge_base]

# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer(stop_words="english")

# Convert documents into numerical vectors
document_vectors = vectorizer.fit_transform(documents)


def get_answer(question):

    # Convert user question into a vector
    question_vector = vectorizer.transform([question])

    # Calculate similarity scores
    similarity_scores = cosine_similarity(
        question_vector,
        document_vectors
    ).flatten()

    # Find the most relevant document
    best_match = similarity_scores.argmax()

    # Check whether a relevant result exists
    if similarity_scores[best_match] < 0.05:
        return "Sorry, I could not find relevant cybersecurity information."

    # Get the matching information
    result = knowledge_base[best_match]

    answer = result["content"]
    source = result["source"]

    return f"{answer}\n\nSource: {source}"
