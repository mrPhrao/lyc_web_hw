import inspect
from django.utils import timezone

# Custom logger 

def logErr(message):
    now = timezone.now()
    formatted = now.strftime("%m.%d.%H.%M.%S")
    print(f"[{formatted}] ERR | BOT | {inspect.currentframe().f_back.f_code.co_name} | {message}")

def logMsg(message):
    now = timezone.now()
    formatted = now.strftime("%m.%d.%H.%M.%S")
    print(f"[{formatted}] MSG | BOT | {inspect.currentframe().f_back.f_code.co_name} | {message}")

def logScs(message):
    now = timezone.now()
    formatted = now.strftime("%m.%d.%H.%M.%S")
    print(f"[{formatted}] SCS | BOT | {inspect.currentframe().f_back.f_code.co_name} | {message}")

