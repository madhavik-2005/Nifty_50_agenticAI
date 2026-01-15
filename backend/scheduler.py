from apscheduler.schedulers.background import BackgroundScheduler
from system_runner import run_system

scheduler = BackgroundScheduler()
scheduler.add_job(run_system, "interval", seconds=30)
scheduler.start()
