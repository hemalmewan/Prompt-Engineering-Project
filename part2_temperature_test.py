## Import necessary libraries and modules
from openai import OpenAI
import os
from dotenv import load_dotenv
from prompts.cot_analyze_v1 import COT_ANALYSIS_PROMPT

## load environment variables from .env file
load_dotenv()
openai_api_key=os.getenv("OPENAI_API_KEY")
gemini_api_key=os.getenv("GEMENI_API_KEY") ## Optional
groq_api_key=os.getenv("GROQ_API_KEY") ## Optional

## validate API keys
if not openai_api_key or not gemini_api_key or not groq_api_key:
    raise ValueError("One or more API keys are missing. Please check your .env file.")

## Define OpenAI client
client=OpenAI(api_key=openai_api_key)

## Load the Scenario Messages text file
with open("data\Scenarios.txt","r",encoding="UTF-8") as file:
    scenario_messages=[f.strip() for f in file.read().split("\n\n") if f.strip()]


## Define the function to analyze temperature sensitivity
def analyze_temperature_sensitivity(scenario_message:str,temperature:float) ->dict:
    """
    Docstring for analyze_temperature_sensitivity
    
    :param scenario_message: Description
    :type scenario_message: str
    :param temperature: Description
    :type temperature: float
    :return: Description
    :rtype: dict
    """
    ## format the prompt with the input scenario message
    prompt=COT_ANALYSIS_PROMPT.replace("{message}",scenario_message)

    ## Call the OpenAI API to analyze the scenario message
    response=client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],
        temperature=temperature, ## Varying temperature parameter
        max_tokens=500
    )

    ## extract the analysis scenario from the response
    analysis_scenario=response.choices[0].message.content.strip()

    ## define the result vector to return the scenario message and analysis report
    result={
        "scenario_message":scenario_message,
        "temperature":temperature,
        "analysis_scenario":analysis_scenario
    }

    return result

## Loop through each scenario message and analyze with different temperature settings
for message in scenario_messages:
    
    print("=================================================")
    print("Analyzing Scenario Message: {}\n".format(message))
    print("=================================================")

    ## Analyze the scenario in CHAOS mode (high temperature) 3 times
    print("CHAOS Mode Analyses:\n")
    for run in range(3):
        chaos_analysis=analyze_temperature_sensitivity(message,temperature=1.0)
        print("CHAOS Mode Analysis Run {}: \n{}".format(run+1,chaos_analysis["analysis_scenario"]))
    
    ## Analyze the scenario in SAFE mode (low temperature) 1 times
    print("\nSAFE Mode Analysis:\n")
    safe_analysis=analyze_temperature_sensitivity(message,temperature=0.0)
    print("SAFE Mode Analysis: \n{}".format(safe_analysis["analysis_scenario"]))
    

    
