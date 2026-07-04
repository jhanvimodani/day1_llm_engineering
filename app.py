import os
from dotenv import load_dotenv
from google import genai
from scraper import fetch_website_contents

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

url = input("Enter website URL: ")

website = fetch_website_contents(url)

system_prompt = """
You are an assistant that summarizes website content.
Give a concise summary highlighting the main points.
Ignore navigation menus, advertisements, and irrelevant text.
Respond in Markdown.
"""

user_prompt = f"""
Summarize this website:

{website}
"""

prompt = system_prompt + "\n\n" + user_prompt

response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents=prompt
)

print("\nSummary:\n")
print(response.text)