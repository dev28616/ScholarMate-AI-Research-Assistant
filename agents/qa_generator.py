from langchain.chains.question_answering import load_qa_chain
from langchain.llms import OpenAI

qa_chain = load_qa_chain(OpenAI(temperature=0), chain_type="stuff")

def generate_qa(text):
    # Use a basic splitting strategy here
    chunks = [text[i:i+1000] for i in range(0, len(text), 1000)]
    qa_pairs = []
    for chunk in chunks:
        result = qa_chain.run(input_documents=[{"page_content": chunk}], question="Generate 2 Q&A pairs from this text")
        qa_pairs.append((f"From text chunk:", result))
    return qa_pairs