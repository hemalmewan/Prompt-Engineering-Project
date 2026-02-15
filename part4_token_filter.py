## Reduce token abuse by filtering out tokens that exceed a certain length.

##import necessary libraries
from utils.token_utils import count_messages_tokens


##number of maximum tokens allowed
MAX_TOKENS=150

def apply_budget_keeper(message:str)-> str:
    """
    Docstring for apply_budget_keeper
    
    :param message: Description
    :type message: str
    :return: Description
    :rtype: str
    """
    ## count the number of tokens in the message
    token_info=count_messages_tokens(
        messages=[{'role':'user','content':message}],
        provider="openai",
        model="gpt-4o-mini")
    
    ## get the extimated token count 
    estimated_token_count=token_info["estimated_total"]

    ## check if the number of tokens exceeds the maximum allowed tokens
    if estimated_token_count > MAX_TOKENS:
        ## truncate the message to fit withing the token limit
        truncated_message=" ".join(message.split()[:MAX_TOKENS//2]) + " ... [TRUNCATED]"
        return truncated_message
    else:
        return message

