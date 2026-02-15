"""
    tot_reasoning_v1.py
    select the optimal rescue route based on the tree of thought reasoning strategy
    exploring multiple reasoning paths to arrive at the best rescue route and optimal travel time.
"""
TOT_REASONING_V1_PROMPT="""
You are a disaster response assistant.

Your task is to select the optimal rescue route based on the three distinct planning branches 
and optimal travel time constraints.

incident_list:
{incident_list}

Travel Time Constraints:
  - Ragama -> Ja Ela:10 mins
  - Ja Ela -> Gampaha:40 mins
  - Ragama -> Gampaha:50 mins(via Ja Ela)

Assumtions:
  -Boat can handle only one incident per stop.
  -Boat has unlimited capacity.
  -All rescues success once reached the incident location.
  -Total Time is cumulative.

Tree of Thought Reasoning steps:

Branch 1:Greedy Strategy
  - Always rescue the highest priority incident first.

Branch 2:Speed Strategy
  - Always rescue the cloestest incident first to minimize travel time.

Branch 3:Logistic Strategy
  -Always rescue the further incident first to avoid isolation.

Evaluation Criteria:For Each Branch
  -Clearly List the Rescue Order.
  -Calculate the Total Travel Time.
  -Calculate the Total Priority Score.

Goal:
  -Select the Optimal Rescue Route Based on the Highest Priority Score and Shortest Travel Time.
  -If there is a tie in Priority Score,choose the route with the shortest travel time.

Respond in the following format:
  Branch 1: Greedy Strategy
    - Rescue Order
    - Total Travel Time in mins
    - Total Priority Score
  
  Branch 2: Speed Strategy
    - Rescue Order
    - Total Travel Time in mins
    - Total Priority Score
  
  Branch 3: Logistic Strategy
   - Rescue Order
   - Total Travel Time in mins
   - Total Priority Score

Final Decision:
    - Optimal Rescue Route
    - Total Travel Time in mins
    - Total Priority Score
    - Reasoning Behind the Decision
  
"""