from fastapi import FastAPI
import uvicorn
import os
from dotenv import load_dotenv

# LangChain Imports
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langserve import add_routes
from transformers import pipeline
from langchain_huggingface import HuggingFacePipeline


# --- Configuration ---
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title='Situation Helper API',
    description='Provides advice, motivation, and solutions based on a given situation.',
    version='1.0.1'
)

# --- Define Chains ---

# 1. Advice Chain: Renamed {input} to {query} to avoid naming conflicts with LangServe's payload structure
prompt_advice = ChatPromptTemplate.from_template('write a one advice based on situation which is {query}')
model_advice = ChatGoogleGenerativeAI(model='gemini-2.5-pro')
parser_advice = StrOutputParser()

# 2. Motivation Chain: Renamed {input} to {query}
prompt_motivation = ChatPromptTemplate.from_template('write one motivation based on this situation {query}')
model_motivation = ChatGroq(model='llama3-8b-8192', temperature=1)
parser_motivation = StrOutputParser()

# 3. Solution Chain: Renamed {input} to {query}
prompt_solution = ChatPromptTemplate.from_template('write solution to get rid from tension or worries based from given situation {query}')
# The summarization pipeline now uses a defined max_length for stability
model_pipeline = pipeline(
    task="summarization",
    model='facebook/bart-large-cnn',
    temperature=0.9,
    max_length=150,
    truncation=True
)

llm_solution = HuggingFacePipeline(pipeline=model_pipeline)
parser_solution = StrOutputParser()


# --- Add Routes ---

add_routes(
    app,
    prompt_advice | model_advice | parser_advice,
    path='/advice'
)

add_routes(
    app,
    prompt_motivation | model_motivation | parser_motivation,
    path='/motivation' # Corrected path spelling
)

add_routes(
    app,
    prompt_solution | llm_solution | parser_solution,
    path='/solution'
)


# --- Run Server ---
if __name__ == '__main__':
    # Using log_level="info" to see routes clearly on startup
    uvicorn.run(app, host='localhost', port=8000, log_level="info")