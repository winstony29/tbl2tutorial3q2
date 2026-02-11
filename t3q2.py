def limit_by_characters(message:str, limit=160) -> str:
    """
    Returns the message if its length is less than the limit.
    Else, returns the first 'limit' characters of the message. 
    """

    if message is None:
        return ""

    if not isinstance(message, str):
        raise TypeError("Message must be a string")
    
    # Handle negative limit
    if limit < 0:
        raise ValueError("Limit must be a non-negative integer")
    
    return message[:limit] 

def l(m,l=160):
    """Unreadable version"""

    return(""if m is None else(str(m)if type(m)!=str else m))[:(l if l>=0 else(_ for _ in()).throw(ValueError("x")))]

def limit_by_words(message:str, limit=20) -> str:
    """
    Returns the message if its length is less than the limit.
    Else, returns the first 'limit' words of the message.

    We define words to be substrings separated by spaces and punctuation in this example.
    """
    return 