from dotenv import load_dotenv
from langchain_huggingface import HuggingFacePipeline
from langchain_core.prompts import PromptTemplate

from transformers.utils.logging import set_verbosity_error

set_verbosity_error()

from transformers import pipeline

from dotenv import load_dotenv
import os

load_dotenv()



model = pipeline(
    task="summarization",
    model='facebook/bart-large-cnn',
    temperature=0.9,
 
)

llm=HuggingFacePipeline(pipeline=model)

prompt_structure=PromptTemplate.from_template("Summarize the following text in concise way: {text}")


chain=prompt_structure|llm

text_to_summarize="""
Artificial intelligence is shaping tomorrow in ways we can’t yet predict. In the next decade, smarter algorithms will personalize education, diagnose diseases faster, and automate routine tasks, freeing humans for creative problem-solving. Quantum computing and neuromorphic chips promise leaps in speed and energy efficiency, while explainable-AI frameworks will make decisions transparent. Ethical guidelines and global cooperation will be key to avoid misuse. As AI blends with the Internet of Things, smart cities will adapt to energy, traffic, and environmental data in real time. The future will see humans and AI partners co-designing solutions that enhance well-being, sustainability, and inclusive growth.
"""

response=chain.invoke({"text":text_to_summarize})

print("AI Summary Response:\n")
print(response)
