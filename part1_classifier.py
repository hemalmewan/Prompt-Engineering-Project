## Import Required Libraries
import pandas as pd
from openai import OpenAI
import os
from dotenv import load_dotenv
from openpyxl.workbook import Workbook
from prompts.few_shot_v1 import FEW_SHOT_v1

## Load environment variables from .env file
load_dotenv()
openai_api_key=os.getenv("OPENAI_API_KEY")
gemini_api_key=os.getenv("GEMENI_API_KEY") ## Optional 
groq_api_key=os.getenv("GROQ_API_KEY")  ## Optional

##validate API keys
if not openai_api_key or not gemini_api_key or not groq_api_key:
    raise ValueError("One or more API keys are missing. Please check your .env file.")

## Initialize OpenAI Client
client=OpenAI(api_key=openai_api_key)

## Load the Sample Message text file
with open("data\Sample_Messages.txt","r",encoding="utf-8") as file:
    messages=file.read()



##define the function to classify messages
def classify_message(message:str) -> dict:
    ## format the prompt with the input message
    prompt=FEW_SHOT_v1.replace("{message}",message)

    ## call the OpenAI API to get  the classification
    response=client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],
        temperature=0.1,
        max_tokens=60
    )

    ## extract the classification from the response
    message_classification=response.choices[0].message.content.strip()

    ##define the result vector to return the message and classification report
    result={
        "message":message,
        "classification":message_classification
    }

    return result


## Loop through each message and classify
classifyMessage=[]
for msg in messages.split("\n"):
    if msg.strip(): ## skip empty lines(i.e. empty messages)
        classification_result=classify_message(msg)
        classifyMessage.append(classification_result)
## Convert the results to a DataFrame for better visualization
df_message_classification=pd.DataFrame(classifyMessage)

##convert it to the excel file
df_message_classification.to_excel("output/classified_messages.xlsx",index=False)
print("Message classification completed and saved to output/classified_messages.xlsx")

"""Message classification using few-shot prompting with OpenAI GPT-4o-mini model."""
