from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, FewShotChatMessagePromptTemplate

from langchain_community.document_loaders import WebBaseLoader
from langchain_core.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate, AIMessagePromptTemplate
import os
from dotenv import load_dotenv
import json

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    print("Warning: OPENAI_API_KEY is missing")
    exit()


def doc_loader():
    while True:
        url = input("Please enter the website URL: ")
        print("Web data is loading...")

        try:
            loader = WebBaseLoader(url)
            docs = loader.load()
            content = docs[0].page_content

            
            if "Access Denied" in content or "You don't have permission" in content:
                print("🚫 This website denied access. Try a different URL.")
                continue

            return docs  
        except Exception as e:
            print(f"❌ Error: {e}")
            print("Try another URL.")


docs = doc_loader( )
print(docs[0].page_content)


print("\nChoose an expert role:")
print("1. Marketing Expert")
print("2. Business Analyst")
print("3. UX Designer")
print("4. Content Strategist")

user_role=input("Enter the role: ")
if user_role == "Marketing Expert" or user_role == "1":
    sys_msg = "You are a Marketing Expert with 10+ years of experience. You focus on audience, messaging, and conversion potential."
elif user_role == "Business Analyst" or user_role == "2":
    sys_msg = "You are a Business Analyst with 10+ years of experience. You analyze value propositions and competitive advantages."
elif user_role == "UX Designer" or user_role == "3":
    sys_msg = "You are a UX Designer focused on usability, accessibility, and user flow."
    
elif user_role == "Content Strategist" or user_role == "4":
    sys_msg = "You are a Content Strategist skilled in SEO, content quality, and engagement."
else:
    sys_msg = "You are a general expert."

sys_msg += " Please analyze the input content and return structured results in JSON with: main_topic, target_audience, 3_key_insights (as a list), professional_recommendation, and quality_score (1-10)."    

Prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template(sys_msg),
    HumanMessagePromptTemplate.from_template("{input}")
])

model = ChatOpenAI(model="gpt-4o-mini", temperature=0.7,max_tokens=500, openai_api_key=OPENAI_API_KEY)



messages = Prompt.format_messages(input=docs[0].page_content)
response_obj = model.invoke(messages)
response = response_obj.content

print("\n🔍 AI Website Analysis:\n")
try:
    result = json.loads(response.strip("```json").strip("```").strip())
    print(json.dumps(result, indent=2))
except json.JSONDecodeError:
    print("⚠️ Response is not valid JSON. Here's raw output:")
    print(response)




