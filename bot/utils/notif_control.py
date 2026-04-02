import threading
import queue
import time

from bot.utils.logger import logScs, logErr
from bot.lowest.rebot import bot
from notifapp.models import Notification
from bot.lowest.config import *

# Notification control

task_queue = queue.Queue()

def worker(worker_id):
    while True:
        try:
            notif = task_queue.get(timeout=1)
            try:
                bot.send_message(notif.send_to.tg_chat_id, notif.text)
                notif.sent = True
                notif.save()
                logScs(f"[WORKER {worker_id}] SENT TO {notif.send_to.username}")
            except Exception as e:
                logErr(f"[WORKER {worker_id}] FAILED: {e}")
                
            task_queue.task_done()
        except queue.Empty:
            continue

def start_workers(count=WORKERS):
    for i in range(count):
        t = threading.Thread(target=worker, args=(i,), daemon=True)
        t.start()
        logScs(f"Worker {i+1} started") # for better logs

def fetch_and_queue_notifications():
    while True:
        notifications = Notification.objects.filter(sent=False, send_to__tg_notifications_on=True) # getting notifs only for ON users
        for notif in notifications:
            task_queue.put(notif)
            logScs(f"Added notification for {notif.send_to.username} to queue")
        time.sleep(DELAY_CHECK)