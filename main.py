from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    openai_api_key="EMPTY",  # vLLM doesn't require a real key
    openai_api_base="http://localhost:8000/v1",
    model="openai/gpt-oss-20b",
)

response = llm.stream("Explain what vLLM is in one sentence.")

for chunk in response:
    print(chunk.text)