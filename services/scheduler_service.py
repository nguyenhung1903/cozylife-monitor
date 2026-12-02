
from contextlib import asynccontextmanager
from apscheduler.schedulers.background import BackgroundScheduler
from fastapi import FastAPI
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from configs import envParams, reportParams


class SchedulerService:
    def __init__(self, discordBot, electricityCalculator, log):
        self.discordBot = discordBot
        self.electricityCalculator = electricityCalculator
        self.log = log
        self.scheduler = BackgroundScheduler(
            timezone="Asia/Ho_Chi_Minh"
        )

    def start(self):
        # Register jobs
        # self.scheduler.add_job(
        #     self.hourly_task,
        #     trigger="cron",
        #     minute=0,
        #     id="hourly_task",
        #     replace_existing=True
        # )

        # self.scheduler.add_job(
        #     self.daily_task,
        #     trigger="cron",
        #     hour=0,
        #     minute=0,
        #     id="daily_task",
        #     replace_existing=True
        # )
        
        # Every Monday at 00:00
        self.scheduler.add_job(
            self.weekly_task,
            "cron",
            day_of_week="mon",
            hour=0,
            minute=0,
            id="weekly_task",
            replace_existing=True
        )

        # First day of every month at 00:00
        self.scheduler.add_job(
            self.monthly_task,
            "cron",
            day=1,
            hour=0,
            minute=0,
            id="monthly_task",
            replace_existing=True
        )

        # First day of every year at 00:00
        self.scheduler.add_job(
            self.yearly_task,
            "cron",
            month=1,
            day=1,
            hour=0,
            minute=0,
            id="yearly_task",
            replace_existing=True
        )
        

        self.scheduler.start()
        self.log.info("Scheduler started")

    def stop(self):
        if self.scheduler.running:
            self.scheduler.shutdown(wait=False)

        self.log.info("Scheduler stopped")

    def hourly_task(self):
        self.log.info("Running hourly task")

    def daily_task(self):
        self.log.info("Running daily task")
        
    def weekly_task(self):
        time_now = datetime.now(ZoneInfo(envParams.TIMEZONE))

        previous_week = time_now - timedelta(days=7)
        iso_year, week, _ = previous_week.isocalendar()

        self.log.info(f"Running weekly task: Week {week}, {iso_year}")

        report = self.electricityCalculator.get_weekly_report(week=week,year=iso_year)
        self.discordBot.notify_electricity_report(report=report,report_type=reportParams.REPORT_TYPES.WEEKLY)
        
    def monthly_task(self):
        time_now = datetime.now(ZoneInfo(envParams.TIMEZONE))
        previous_month = (time_now.replace(day=1) - timedelta(days=1))
        
        self.log.info(f"Running monthly task: {previous_month.month}/{previous_month.year}")
        
        report = self.electricityCalculator.get_monthly_report(month=previous_month.month,year=previous_month.year)
        self.discordBot.notify_electricity_report(report=report, report_type=reportParams.REPORT_TYPES.MONTHLY)

    def yearly_task(self):
        time_now = datetime.now(ZoneInfo(envParams.TIMEZONE))
        previous_year = time_now.year - 1
        
        self.log.info(f"Running yearly task: {previous_year}")
        
        report = self.electricityCalculator.get_yearly_report(year=previous_year)
        self.discordBot.notify_electricity_report(report=report, report_type=reportParams.REPORT_TYPES.YEARLY)


    @asynccontextmanager
    async def lifespan(self, app: FastAPI):
        self.start()

        try:
            yield
        finally:
            self.stop()
