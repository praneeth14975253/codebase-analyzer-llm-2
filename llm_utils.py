import json
import re
from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=4000,
    chunk_overlap=200
)

def split_text(text):
    return splitter.split_text(text)

def get_llm(model):
    return ChatOpenAI(
        model=model,
        temperature=0
    )

def ask_llm(llm, prompt):
    response = llm.invoke([
        ("system", "Use only supplied code and return valid JSON."),
        ("user", prompt)
    ])

    content = str(response.content)
    content = re.sub(r"^```(?:json)?", "", content)
    content = content.replace("```", "").strip()

    return json.loads(content)
