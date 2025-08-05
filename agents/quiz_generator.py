from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate

quiz_prompt = PromptTemplate.from_template("""
Based on the following research text, generate one MCQ with 1 correct answer and 3 distractors:

{text}

Format:
Question:
Options:
- A)
- B)
- C)
- D)
Answer:
""")

def generate_quiz(text):
    chunks = [text[i:i+1000] for i in range(0, len(text), 1000)]
    quiz_items = []
    llm = OpenAI(temperature=0.3)
    for chunk in chunks[:3]:
        output = quiz_prompt | llm
        result = output.invoke({"text": chunk})
        question_block = {
            "question": result.split("Options:")[0].replace("Question:", "").strip(),
            "options": [opt.strip("- ") for opt in result.split("Options:")[1].split("Answer:")[0].split("\n") if opt.strip()],
        }
        quiz_items.append(question_block)
    return quiz_items