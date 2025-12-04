import os
from dotenv import load_dotenv

# --- CORRECT IMPORTS ---
# 1. LLM Connector (Correct Capitalization)
from langchain_google_genai import ChatGoogleGenerativeAI

# 2. Prompt Template (Correct Capitalization)
from langchain_core.prompts import ChatPromptTemplate

# 3. Output Parser (Correct Module name 'output_parsers' and Capitalization)
from langchain_core.output_parsers import StrOutputParser

# Load environment variables (including the API key) from the .env file
load_dotenv()

# --- INITIALIZATION ---
# 'gemini-2.5-flash' is often recommended for fast, cost-effective scaling.
llm = ChatGoogleGenerativeAI(model="gemini-2.5-pro")

# Define the Prompt Template
prompt = ChatPromptTemplate.from_messages([
    # System message sets the tone and rules
    ("system", "You are a friendly and concise AI assistant. You must answer in 3 words or less."),
    # User message holds the variable input
    ("user", "{input}") 
])

# Define the Output Parser
parser = StrOutputParser()

# Construct the LCEL Chain: Prompt -> LLM -> Parser
chain = prompt | llm | parser

# --- EXECUTION ---
# Invoke means to run the chain once, passing the input variable to the prompt
print("--- Running AI Chain ---")
input_query = "do you think Ai will replace human and job?"
print(f"User Input: '{input_query}'")

try:
    response = chain.invoke({"input": input_query})
    
    print("\nAI Response:")
    print(response.strip())

except Exception as e:
    # This will catch errors related to API key, model access, or network issues
    print(f"\nAn error occurred during API call. Please check your API key and model name.")
    print(f"Error details: {e}")

print("------------------------")