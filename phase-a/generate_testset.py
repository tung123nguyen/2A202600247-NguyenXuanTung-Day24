from ragas.testset import TestsetGenerator
from ragas.testset.evolutions import simple, reasoning, multi_context
from langchain_community.document_loaders import DirectoryLoader
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from dotenv import load_dotenv

load_dotenv("../.env")

# Load documents from Day 18
loader = DirectoryLoader("../../Day18-Track3-Production-RAG/data", glob="**/*.md")
documents = loader.load()

# Split documents to prevent context length errors
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
splits = text_splitter.split_documents(documents)

# Setup generator
generator = TestsetGenerator.from_langchain(
    generator_llm=ChatOpenAI(model="gpt-4o-mini"),
    critic_llm=ChatOpenAI(model="gpt-4o-mini"),
    embeddings=OpenAIEmbeddings(),
)

# Generate test set
print("Generating testset... This may take a few minutes.")
testset = generator.generate_with_langchain_docs(
    documents=splits,
    test_size=50,
    distributions={
        simple: 0.5,
        reasoning: 0.25,
        multi_context: 0.25
    }
)

# Save
testset.to_pandas().to_csv("testset_v1.csv", index=False)
print("Saved to testset_v1.csv")
