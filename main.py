from utils.llm_chain import get_llm_chain
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful translator. Translate the given text to {language} and provide the pronunciation along with the word in English."),
    ("human", "{message}")
])


chain = get_llm_chain(prompt)
print(chain)
response = chain.invoke({"message": 'Hello', "language": 'Tamil'})
print(response)