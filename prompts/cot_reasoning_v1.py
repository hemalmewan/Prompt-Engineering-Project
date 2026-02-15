"""
    cot_reasoning_v1.py
    Analyze the each incident scenario step by step reasoning using Chain of Thought prompting.
    Assign the priority score based on the analysis and return the result.
"""

COT_REASONING_PROMPT="""
 Analyze the following incident scenario step by step.
 Assign a priority score from 1 to 10 based on the following criteria:

 Criteria for Priority Score:
  - Base Score:5
  - +2 if Age >60 or Age<5
  - +3 if need is Rescue 
  - +1 if need is Medical or Insulin

  Incident Scenario:
  {incident}

  Provide the reasoning steps and overall final score in the format below:
  Final Score: X/10

"""