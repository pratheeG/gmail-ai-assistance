from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from utils.groq_utils import get_groq_llm


def get_llm_chain(prompt_template: ChatPromptTemplate):
    llm = get_groq_llm()
    output_parser = StrOutputParser()
    prompt = prompt_template
    return prompt | llm | output_parser
