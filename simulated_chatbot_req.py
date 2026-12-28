#AI request decision map

"""

Decision Rules:

IF the service is not active (service_active is False) THEN reject the request and display a service unavailable message.

ELSE IF the question is empty after removing leading and trailing spaces (question.strip() == "") THEN reject the request and ask the user to enter a question.

ELSE IF the length of the cleaned question is greater than max_characters (80) THEN reject the request and tell the user the question is too long.

ELSE (the service is active, the question is non-empty, and its length is within 80 characters) THEN accept the request and proceed to answer the question.


"""