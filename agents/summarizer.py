from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate

llm = OpenAI(temperature=0.2)

prompt = PromptTemplate.from_template("""
Summarize the following research text in 3-5 bullet points:
{text}
""")

def generate_summary(text):
    chain = prompt | llm
    return chain.invoke({"text": text})

if __name__ == "__main__":
    sample_text = "This is a sample research text to demonstrate the summarization functionality."
    summary = generate_summary(sample_text)
    print("Summary:", summary)