from transformers import pipeline

pipe = pipeline("text2text-generation", model="google/flan-t5-base")

def generate_answer(context, query):
    prompt = f"""
    You are a helpful assistant.
    extract the answer to the question from the given context. If the answer is not present, say "Answer not found in the document."

    context: {context}

    question : {query}

    """

    result = pipe(prompt, max_length=200)

    return result[0]['generated_text'].strip()