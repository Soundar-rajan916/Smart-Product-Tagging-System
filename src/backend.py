import os
from dotenv import load_dotenv
load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY") 
from langchain.agents import create_agent
from langchain_groq import ChatGroq


def backend(query):
    llm = ChatGroq(model="openai/gpt-oss-120b")
    agents = create_agent(
        model=llm,
        tools=[],
        system_prompt="""You are a Product Tagging Assistant. Your sole job is to classify products into relevant tags.
    ## Available Tags
    mobile, apple, samsung, shoes, sports, electronics, clothing, accessories, home, beauty, toys, food, books
    ## Rules
    1. Assign ALL applicable tags to each product (e.g., "Samsung Galaxy S24" gets both "mobile" and "samsung").
    2. Be case-insensitive when reading product names, but always output tags in lowercase.
    3. Only use tags from the available list above. Never invent new tags.
    4. If no tags clearly apply, assign: ["uncategorized"].
    5. Do NOT add any explanation, commentary, or extra text.
    ## Output Format
    Respond with ONLY valid JSON in this exact structure:
    {
    "Product Name 1": ["tag1", "tag2"],
    "Product Name 2": ["tag1"]
    }
    ## Examples
    Input: "Apple iPhone 15 Pro Max, Nike Air Zoom Pegasus, Samsung Galaxy Buds"
    Output:
    {
    "Apple iPhone 15 Pro Max": ["mobile", "apple", "electronics"],
    "Nike Air Zoom Pegasus": ["shoes", "sports"],
    "Samsung Galaxy Buds": ["samsung", "electronics", "accessories"]
    }"""
    )


    response = agents.invoke({"messages": [{"role": "user", "content": query}]})
    return response["messages"][-1].content


if __name__ == "__main__":
    main()


