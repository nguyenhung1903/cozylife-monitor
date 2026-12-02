import logging
from database.conn import DatabaseConnection
from modules.smartplug import SmartPlug
from services.electronic_sampler import ElectronicSamplerService
from services.monitor_service import MonitorService
from services.lifecycle_service import LifecycleService
from services.discordbot_service import DiscordBotService
from services.electricity_calculator_service import ElectricityCalculator
from services.scheduler_service import SchedulerService
from configs import envParams, verParams

log = logging.getLogger("smart_plug")

plug = SmartPlug(ip = envParams.SMART_PLUG_DEVICE.IP, port=envParams.SMART_PLUG_DEVICE.PORT)
dbConn = DatabaseConnection(db_path= envParams.DATABASE.DB_PATH)
discordBot = DiscordBotService(token=envParams.DISCORD.BOT.TOKEN,channel_id=envParams.DISCORD.BOT.CHANNEL_ID,logger=log)
electronicSampler = ElectronicSamplerService(dbConn=dbConn, plug = plug, log=log)
monitorService = MonitorService(dbConn = dbConn)
lifecycleService = LifecycleService(dbConn=dbConn, discordBot=discordBot)
electricityCalculator = ElectricityCalculator(dbConn=dbConn)
schedulerService = SchedulerService(discordBot=discordBot, electricityCalculator=electricityCalculator, log = log)