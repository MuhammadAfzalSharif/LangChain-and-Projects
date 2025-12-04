import os
from groq import Groq
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from dotenv  import load_dotenv

load_dotenv()

#! --- Prerequisites ---
# Ensure you have the necessary packages installed:
#* pip install langchain-groq langchain_core

#* The Groq client automatically uses the GROQ_API_KEY environment variable.
# Make sure you set it in your environment:
#  export GROQ_API_KEY="your-secret-key-that-starts-with-gsk_..."

# 1. Define the ChatGroq model
# The model name "openai/gpt-oss-20b" is non-standard for Groq. We'll use 
# a fast, Groq-optimized model like Llama 3 8B.
llm = ChatGroq(model="meta-llama/llama-4-scout-17b-16e-instruct", temperature=1)


# 2. Define the conversation history (from your original example)
# LangChain uses specific message classes (SystemMessage, HumanMessage, AIMessage)
# to maintain conversation structure.

# The first two messages define the initial context and the first user query/response.
history = [
    SystemMessage(content="you are my freidly teacher"),
    HumanMessage(content="hello tell me about 100 word about ai future\n"),
    AIMessage(content="Artificial intelligence is shaping tomorrow in ways we can’t yet predict. In the next decade, smarter algorithms will personalize education, diagnose diseases faster, and automate routine tasks, freeing humans for creative problem-solving. Quantum computing and neuromorphic chips promise leaps in speed and energy efficiency, while explainable-AI frameworks will make decisions transparent. Ethical guidelines and global cooperation will be key to avoid misuse. As AI blends with the Internet of Things, smart cities will adapt to energy, traffic, and environmental data in real time. The future will see humans and AI partners co-designing solutions that enhance well-being, sustainability, and inclusive growth."),
    HumanMessage(content="what are technology cuurrently in building process\n"),
    AIMessage(content="Sure! Here’s a quick, friendly rundown of the tech that’s **currently under construction or in the early-stage of development**—the kinds of gadgets and systems that could be on our desks, roads, or in our homes within the next few years:\n\n| Technology | What It Does | Why It’s Exciting |\n|------------|--------------|-------------------|\n| **5G-to-7G wireless** | Faster, lower-latency connectivity for everything from AR glasses to self-driving cars. | Enables real-time, high-bandwidth data streams—think instant video calls and instant sensor feedback. |\n| **Edge AI chips** | Tiny processors that run AI models right on devices (phones, cameras, IoT sensors). | Cuts cloud traffic, boosts privacy, and powers instant on-device decisions (e.g., facial recognition on the spot). |\n| **Quantum-in-a-chip** | Miniaturized quantum processors that could solve specific problems (cryptography, materials simulation) far quicker than today’s CPUs. | Could unlock new materials, faster drug discovery, and next-gen encryption. |\n| **Neural-interface headsets** | Brain-computer links that read and sometimes write simple commands. | Opens doors to new ways of controlling devices, rehabilitating paralysis, or enhancing learning. |\n| **Self-healing concrete** | Concrete mixed with bacteria that produce limestone when cracks form. | Extends the life of buildings and roads, cutting maintenance costs and waste. |\n| **Solar-powered drones** | Drones that can recharge on the spot using solar panels. | Makes long-duration aerial surveys and delivery possible without the need for frequent battery swaps. |\n| **AI-driven design tools** | Software that can generate architecture, fashion, or product designs from a few prompts. | Lets humans focus on creative vision while the AI handles the heavy lifting of iterations. |\n| **Bioprinting organs** | 3-D printers that layer living cells to create tissues or even organs. | A potential future cure for organ shortages and a huge leap in medical research. |\n\nThese are the “build-in-progress” techs that researchers and companies are pushing today. Many are still proving themselves in labs, but the road from prototype to everyday product is already opening—and it’s moving fast!"),
]

# 3. Define the new (next) user input for the model to respond to
new_user_input = "explain islam in 3 sentenece"


# 4. Create the Prompt Template to hold history and the next input
# The MessagesPlaceholder dynamically injects the existing 'history' list.
prompt = ChatPromptTemplate.from_messages(
    [
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
    ]
)

# 5. Combine the model and prompt into a simple chain
chain = prompt | llm

# 6. Call the chain with the full history and the new input
print(f"User Input: {new_user_input}\n")
print("LangChain ChatGroq Response:\n---\n")

# Combine the fixed history with the new user input for the next turn
response = chain.invoke(
    {
        "chat_history": history,
        "input": new_user_input,
    }
)

# LangChain makes it easy to stream/print the final output
print(response.content)

print("\n---\n")