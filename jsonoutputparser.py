from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm_obj = ChatOpenAI()

parser_obj = JsonOutputParser()

template = PromptTemplate(
    template="Give me location , year , date when India won first world cup in cricket \n {format_instruction}",
    input_variables=[],
    partial_variables={'format_instruction':parser_obj.get_format_instructions()}
)

print(f"Input Prompt to LLM is : {template}")

chain = template | llm_obj | parser_obj

final_resp = chain.invoke({})

print(f"Final resp in JSON format is : {final_resp}")