from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser, PydanticOutputParser
from pydantic import BaseModel,Field

load_dotenv()
 
llm = ChatGroq(
    model = "llama-3.3-70b-versatile",
    temperature = 0.5,
)
prompt = ChatPromptTemplate.from_template(
    """tell me the best 5 prime ministers of {country},
    in the format name, tenure, years, significant change, impact
    """
)
# chain = prompt | llm | JsonOutputParser()
# resp = chain.invoke({"country":"Andhra Pradesh"})
# print(resp)

# Pydantic
class Cricketers(BaseModel):
    name:str =  Field(description="Name of the Cricketer")
    age:int = Field(description="Vayasu")
    strikerate:float = Field(description="Performance")

parser = PydanticOutputParser(pydantic_object = Cricketers)

pydantic_prompt = ChatPromptTemplate.from_template(
    """ give the 5 best cricketers of all time from {country} 
    in the name, age, strikerate Format.
    """ )

pydantic_chain = pydantic_prompt | llm | parser
resp = pydantic_chain.invoke({
    "country": "India"
})  
print(resp)
