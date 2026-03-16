from operator import add
from dotenv import load_dotenv
from langchain_groq import ChatGroq
#from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from fastapi import FastAPI
from langserve import add_routes

load_dotenv()

model = ChatGroq(model="llama-3.1-8b-instant")

system_prompt = "Translate the following into {language}"
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt), ("user", "{text}")
    ]
)

parser = StrOutputParser()
chain = prompt_template | model | parser
app = FastAPI(
    title="Translator App",
    version="1.0.0",
    description="Translation chat bot",
)

add_routes(
    app,chain,path="/chain"
)


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)




