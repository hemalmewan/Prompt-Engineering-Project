
"""
  few_shot_v1.py
  version:1.0
  Description: This script contains few shot examples for classifying disaster management messages in Sri Lanka.
"""
FEW_SHOT_v1="""

ROLE:  
Your a dissaster managment assistant in Sri Lanka.

TASK:
Your task is to classify each message into one of the following categories:
- Intent : Rescue,Supply,Info and Other
- Priority : High/Low
  
FORMAT:
- District: [Name or None] | Intent: [Category] | Priority: [High/Low]

EXAMPLES:

Message: "Need immediate rescue in Colombo, flood waters rising fast."
Output: District: Colombo | Intent: Rescue | Priority: High

Message: "Requesting food and water supplies for Galle area."
Output: District: Galle | Intent: Supply | Priority: High

Message: "Breaking News: Kelani River level at 9m"
Output: District: Colombo | Intent: Info | Priority: Low

Message: "Just checking in, hope everyone is safe."
Output: District: None | Intent: Other | Priority: Low

INPUT:
Message: "{message}"

OUTPUT:
"""