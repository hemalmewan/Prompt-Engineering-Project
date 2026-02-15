## Import Required Libraries
from openai import OpenAI
import os
from dotenv import load_dotenv
from prompts.cot_reasoning_v1 import COT_REASONING_PROMPT
import pandas as pd
from prompts.tot_reasoning_v1 import TOT_REASONING_V1_PROMPT
import re
from part4_token_filter import apply_budget_keeper

## Load Environment Variables from .env file
load_dotenv()
openai_api_key=os.getenv("OPENAI_API_KEY")
gemini_api_key=os.getenv("GEMENI_API_KEY") ## Optional
groq_api_key=os.getenv("GROQ_API_KEY")   ## Optional

## validate API keys
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY is missing. Please check your .env file.")

## Define the OpenAI client
client=OpenAI(api_key=openai_api_key)

## Load the incident scenario text file
with open("data\Incidents.txt","r",encoding="UTF-8") as file:
    incident_scenarios=[line.strip() for line in file if line.strip()]



header=incident_scenarios[0]
data_rows=incident_scenarios[1:]

## store each incident scenario in dictionary format
incident_data=[]

for incident in data_rows:
    details=[item.strip() for item in incident.split("|")]

    incident_dict={
        "ID":details[0],
        "Time":details[1],
        "Area":details[2],
        "People":details[3],
        "Ages":details[4],
        "Needs":details[5],
        "Message":apply_budget_keeper(details[6])
    }

    incident_data.append(incident_dict) ##store each incident scenario dictionary in the list


## Define the function to convert the structure incident to prompt format

def format_incident_prompt(incident:dict) -> str:
    """
    Docstring for format_incident_prompt
    
    :param incident: Description
    :type incident: dict
    :return: Description
    :rtype: str
    """

    prompt_message=f"""
        ID:{incident['ID']}
        Time:{incident['Time']}
        Area:{incident['Area']}
        People:{incident['People']}
        Ages:{incident['Ages']}
        Needs:{incident['Needs']}
        Message:{incident['Message']}
   """
    
    return prompt_message

## Define the function to analyze the each indicident scenario step by step reasoning
def analyze_incident_scenario(incident:dict) -> dict:
    """
    Docstring for analyze_incident_scenario
    
    :param incident: Description
    :type incident: dict
    :return: Description
    :rtype: dict
    """

    ## format the prompt with the input incident scenario
    prompt=COT_REASONING_PROMPT.format(
          incident=format_incident_prompt(incident)
    )
    
    ## Call the OpenAI API to analyze the incident scenario
    response=client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                'role':'user',
                'content':prompt
            }
        ],
        temperature=0.4,
        max_tokens=500
    )

    ## extract the analysis scenario from the response
    analyze_scenario=response.choices[0].message.content.strip()

    ## define the result vector to return the incident scenario and analysis report
    result={
        "incident":incident,
        "analysis_scenario":analyze_scenario
    }

    return result


## Wrtie the function to extract the priority score from the analysis report
def extract_priority_score(analysis_report:str) -> int:
    """
    Docstring for extract_priority_score
    
    :param analysis_report: Description
    :type analysis_report: str
    :return: Description
    :rtype: int
    """

    ## Use regular expression to find the final score in the format "Final Score: X/10"
    match=re.search(r"Final Score:\s*(\d+)/10",analysis_report)

    if match:
        priority_score=int(match.group(1))
    else:
        priority_score=0  ## default score if not found

    return priority_score

## Filter the most critical incidents based on priority score threshold
PRIORITY_SCORE_THRESHOLD=8

def filter_critical_incidents(incident_list:list, threshold:int) -> list:
    """
    Docstring for filter_critical_incidents
    
    :param incident_list: Description
    :type incident_list: list
    :param threshold: Description
    :type threshold: int
    :return: Description
    :rtype: list
    """

    critical_incidents=[inc for inc in incident_list if inc.get("Priority Score",0) >=threshold]

    ##validate the critical incidents
    if not critical_incidents:
        print("No critical incidents found with Priority Score above the threshold.")


    return critical_incidents


## define an empty vector
highest_priority_incidents=[]

## format the indicent to pass the tot reasoning prompt
def format_incident_list(incident_list:list) ->str:
    """
    Docstring for format_incident_list
    
    :param incident_list: Description
    :type incident_list: list
    :return: Description
    :rtype: str
    """

    formatted_incidents=""

    for inc in incident_list:
        formatted_incidents+=f"""
        ID:{inc['ID']}, Area:{inc['Area']}, Priority Score:{inc.get('Priority Score','N/A')}
        """

    return formatted_incidents

## Define the function to extract the optimal rescue route from those critical incidents
def extract_optimal_rescue_route(formatted_incident_list:str) -> str:
    """
    Docstring for extract_optimal_rescue_route

    :param formatted_incident_list: Description
    :type formatted_incident_list: str
    :return: Description
    :rtype: str
    """

    prompt=TOT_REASONING_V1_PROMPT.format(
        incident_list=formatted_incident_list
    )

    ## Call the OpenAI API to analyze the incident scenario
    response=client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],
        temperature=0.5,
        max_tokens=800
    )
    ## extract the optimal rescue route from the response
    optimal_rescue_route=response.choices[0].message.content.strip()
    return optimal_rescue_route


## Main Execution
if __name__=="__main__":
    ## Loop through each indicedent to analyze the senario step by step reasoning and provide priority score
    for inc in incident_data:
        incident_analysis=analyze_incident_scenario(inc)
        print("=================================================")
        print("Analyzing Incident ID: {}\n".format(inc["ID"]))
        print("=================================================")
        print("Incident Analysis Report: \n{}".format(incident_analysis["analysis_scenario"]))
        print("\n\n")

        ## extract the priority score from the analysis report
        priority_score=extract_priority_score(incident_analysis["analysis_scenario"])
        ## Add the priority score to the incident dictionary
        inc["Priority Score"]=priority_score
    
    ## Filter the most critical incidents based on priority score threshold
    highest_priority_incidents=filter_critical_incidents(incident_data,PRIORITY_SCORE_THRESHOLD)
    ## format the incident list to pass the tot reasoning prompt
    formatted_incident_list=format_incident_list(highest_priority_incidents)
    ## extract the optimal rescue route from those critical incidents
    optimal_rescue_route=extract_optimal_rescue_route(formatted_incident_list)
    print("=================================================")
    print("Optimal Rescue Route based on Tree of Thought Reasoning:\n")
    print("=================================================")
    print(optimal_rescue_route)

