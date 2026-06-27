from langchain_openai import ChatOpenAI, OpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm_obj = ChatOpenAI()

template1 = PromptTemplate(
    template="Write down a summary of this {topic} in 2 lines",
    input_variables=['topic']
)

template2 = PromptTemplate(
    template='Cut down summary to one line \n {text}',
    input_variables=['text']
)

""" prompt1 = template1.invoke({'topic':'cricket'})

resp1 = llm_obj.invoke(prompt1)

prompt2 = template2.invoke({'text':resp1.content})

resp2 = llm_obj.invoke(prompt2)

print(resp2) """

#Using the Stroutput parser to achieve above functionality

parser_obj = StrOutputParser()

chain_obj = template1 | llm_obj | parser_obj | template2 | llm_obj | parser_obj

final_resp = chain_obj.invoke({'topic':'cricket'})

print(f"Final response from above chain is : {final_resp}")

