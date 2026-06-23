from google import genai
from dotenv import load_dotenv
import os
import fitz

def load_api():
    load_dotenv()
    api_key =os.getenv("GEMINI_API_KEY")
    client=genai.Client(api_key=api_key)
    return client

def extract_text(pdf_path):
    pdf=fitz.open(pdf_path)
    text=""
    for page in pdf:
        page_text=page.get_text()
        text+=page_text
    pdf.close()
    return text

def summarise_text(client,text):
    prompt=f'''You are a helpful study assistant.

    Summarize the following document{text} in 10 concise bullet points for a first-year engineering student.'''
    summary=client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return summary.text

def main():
    try:
        client=load_api()
        pdf_path="Strings_in_C_Notes.pdf"
        text=extract_text(pdf_path)
        print("===PDF_Summarizer===")
        summary=summarise_text(client,text)
        print(summary)
    except Exception as e:
        print("\n ERROR:")
        print(type(e).__name__)
        print(e)
if __name__=="__main__":
    main()