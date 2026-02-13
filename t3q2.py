import re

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
    if not isinstance(message, str):
        raise TypeError("message must be a string")

    if limit < 0:
        raise ValueError("limit must be non-negative")

    # Extract words (letters + numbers)
    words = re.findall(r"\b\w+\b", message) 
    """
    Regex: r"" means raw string literal, \w => word character, \b => word boundary.
    therefore, Match a sequence of one or more word characters that is fully enclosed by word boundaries.
    """

    if len(words) <= limit:
        return message

    return " ".join(words[:limit])


def limit_by_words_recursive(message: str, limit: int=20, words:list=None, index:int=0) -> str:
    """
    RECURSIVE VERSION: Limits message to first 'limit' words using recursion.
    Returns Message limited to first 'limit' words
    """
    # Base case: First call - extract words
    if words is None:
        if not isinstance(message, str):
            raise TypeError("message must be a string")
        if limit < 0:
            raise ValueError("limit must be non-negative")

        words = re.findall(r"\b\w+\b", message)

        if len(words) <= limit:
            return message

        return limit_by_words_recursive(message, limit, words, 0)

    if index >= limit:
        return ""

    current_word = words[index]

    remaining = limit_by_words_recursive(message, limit, words, index + 1)

    if remaining:
        return current_word + " " + remaining
    else:
        return current_word