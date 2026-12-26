"""Non-sequential identifiers for application records."""
import re
from uuid import uuid4


def new_user_id():
    return f"usr_{uuid4().hex}"

def new_session_id():
    return f"ses_{uuid4().hex}"

def new_conversation_id():
    return f"con_{uuid4().hex}"

def new_message_id():
    return f"msg_{uuid4().hex}"

def new_ticket_id():
    return f"tkt_{uuid4().hex}"

def valid_id(value, prefix):
    return bool(re.fullmatch(prefix + r"_[0-9a-f]{32}", value or ""))
