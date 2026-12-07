
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

# 1. Load environment variables
load_dotenv()

# 2. Initialize Ollama model
llm = ChatOllama(
    model="qwen2.5:0.5b",
    temperature=0
)

print("Ollama model initialized successfully!")

# 3. Define prompt
prompt = """
Suggest exactly 5 healthy breakfast ideas.

Rules:
1. Give exactly 5 ideas.
2. Use numbered format (1 to 5).
3. Write only one line for each idea.
4. Do not give any introduction.
5. Suggest healthy breakfast options.
6. Prefer balanced options with protein, fiber, and nutritious ingredients.
"""

# 4. Invoke the model
reply = llm.invoke(prompt)

# 5. Print only the response text
print("\n5 Healthy Breakfast Ideas:\n")
print(reply.content)
