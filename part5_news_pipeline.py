import pandas as pd
import os
from openai import OpenAI
from dotenv import load_dotenv
from openpyxl.workbook import Workbook
from prompts.json_extract_v1 import JSON_EXTRACT_PROMPT
from schemas.crisis_event import CrisisEvent
import logging

##Load enviromental variables
load_dotenv()
openai_api_key=os.getenv("OPENAI_API_KEY")
gemini_api_key=os.getenv("GEMENI_API_KEY")
groq_api_key=os.getenv("GROQ_API_KEY")

## check wheather api key exist or not
if not openai_api_key:
    raise ValueError("Missing Open AI api key from the .env file")

##Initialize the open ai client
client=OpenAI(api_key=openai_api_key)

##read the News Feed.txt file
with open("data/News_Feed.txt","r",encoding="utf-8") as file:
    news_item=[line.strip() for line in file if line.strip()] 


##define the function to check each news item is related to the flooding or disaster event
def extract_json_format_news(news:str)-> str:
    ##clssify the prompt
    prompt=JSON_EXTRACT_PROMPT.replace("{text}",news)

    ##call openai LLM to classify the each news 
    response=client.chat.completions.create(
        messages=[
            {
              'role':'user',
              'content':prompt
              }
                ],
        model="gpt-4o-mini",
        temperature=0.3,
        max_tokens=500  
    )

    return response.choices[0].message.content.strip()

def clean_llm_json(output: str) -> str:
    """
    Remove markdown code fences from LLM JSON output.
    """
    output = output.strip()

    if output.startswith("```"):
        output = output.replace("```json", "")
        output = output.replace("```", "")
        output = output.strip()

    return output


## validate the Crisit Event using pydantic

valid_news=[]

for item in news_item:
    response_output=extract_json_format_news(item)

    if response_output=="INVALID":
        logging.warning("Not a flooding or disaster event.Skipped!!!!!!!!!")
        continue

    try:
        clean_json=clean_llm_json(response_output)
        event=CrisisEvent.model_validate_json(clean_json)
        valid_news.append(event)
        print("Flooding or Disaster Event Found.Add!!!!!")

    except Exception as e:
        logging.warning(f"Invalide json format:{e}")

##convert these validate news into excel report
df_valid_new=pd.DataFrame([e.model_dump() for e in valid_news])
df_valid_new.to_excel("output/flood_report.xlsx",index=False)
print("Flood Report save successfully!!!!!!!!")

