from langchain_community.document_loaders import TextLoader
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id='openai/gpt-oss-20b',
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN")
)

model = ChatHuggingFace(llm = llm)

prompts = PromptTemplate(
    template='Generate 5 line the summary on this topic \n {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

loader = TextLoader('sample.txt')
docs = loader.load()

#print(docs)

print(docs[0])

chain = prompts | model | parser


result = chain.invoke({'topic': docs[0].page_content})
print(result)