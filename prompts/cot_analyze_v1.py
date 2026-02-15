"""
    cot_analyze_v1.py
    version:1.0
    Description: This script contains chain of thought analysis prompt for disaster management messages in Sri Lanka.
"""

COT_ANALYSIS_PROMPT="""
    
ROLE:
 Your a disaster response analyst in Sri Lanka.

TASK:
  Analyze the following disaster managment message step by step

  IDENTIFY:
    1. key risk factors mentioned in the message
    2. Required actions to be taken
    3. Uncertainties or additional information needed
    4. Potential impact on affected communities
    5. Suggested resources or support needed

Scenario:
    Message: "{message}"

Reasoning:

"""