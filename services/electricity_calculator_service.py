from datetime import date, datetime, timedelta
from configs import schemaParams, reportParams
from contextlib import closing

SECONDS_PER_HOUR = 3_600
WATTS_PER_KILOWATT = 1_000
WATT_SECONDS_PER_KWH = 3_600_000

class ElectricityCalculator:
    def __init__(self, dbConn):
        self.dbConn = dbConn

    def get_weekly_report(self, week: int, year: int):
        table = schemaParams["RANGES"]["week"]["table"]
        energy, seconds, peak = schemaParams["COLUMNS"][table]

        # ISO week: Monday 00:00:00
        start_date = date.fromisocalendar(year, week, 1)
        end_date = start_date + timedelta(days=7)

        start = int(datetime.combine(start_date, datetime.min.time()).timestamp())
        end = int(datetime.combine(end_date, datetime.min.time()).timestamp())

        sql = f"""
            SELECT
                SUM({energy}) AS energy,
                SUM({seconds}) AS seconds,
                MAX({peak}) AS peak
            FROM {table}
            WHERE ts >= ? AND ts < ?
        """

        with closing(self.dbConn._connect()) as conn:
            row = conn.execute(sql, (start, end)).fetchone()
        
        energy_kwh = round((row[0] or 0) / reportParams.WATT_SECONDS_PER_KWH, 4)
        return {
            "week": week,
            "year": year,
            "start_date": start_date,
            "end_date": end_date - timedelta(days=1),
            "energy_kwh": energy_kwh,
            "total_cost": round(energy_kwh * reportParams.PRICE_PER_KILOWATT, 2),
            "price_type": reportParams.PRICE_TYPE,
            "seconds": row[1] or 0,
            "peak": row[2] or 0
        }
            
    def get_monthly_report(self, month: int, year: int):
        table = schemaParams["RANGES"]["month"]["table"]
        energy, seconds, peak = schemaParams["COLUMNS"][table]

        start_date = date(year, month, 1)
        end_date = (
            date(year + 1, 1, 1)
            if month == 12
            else date(year, month + 1, 1)
        )

        start = int(datetime.combine(start_date, datetime.min.time()).timestamp())
        end = int(datetime.combine(end_date, datetime.min.time()).timestamp())

        sql = f"""
            SELECT
                SUM({energy}) AS energy,
                SUM({seconds}) AS seconds,
                MAX({peak}) AS peak
            FROM {table}
            WHERE ts >= ? AND ts < ?
        """

        with closing(self.dbConn._connect()) as conn:
            row = conn.execute(sql, (start, end)).fetchone()

        energy_kwh = round((row[0] or 0) / reportParams.WATT_SECONDS_PER_KWH, 4)
        return {
            "month": month,
            "year": year,
            "start_date": start_date,
            "end_date": end_date - timedelta(days=1),
            "energy_kwh": energy_kwh,
            "total_cost": round(energy_kwh * reportParams.PRICE_PER_KILOWATT, 2),
            "price_type": reportParams.PRICE_TYPE,
            "seconds": row[1] or 0,
            "peak": row[2] or 0
        }


    def get_yearly_report(self, year: int):
        table = schemaParams["RANGES"]["year"]["table"]
        energy, seconds, peak = schemaParams["COLUMNS"][table]

        start_date = date(year, 1, 1)
        end_date = date(year + 1, 1, 1)

        start = int(datetime.combine(start_date, datetime.min.time()).timestamp())
        end = int(datetime.combine(end_date, datetime.min.time()).timestamp())

        sql = f"""
            SELECT
                SUM({energy}) AS energy,
                SUM({seconds}) AS seconds,
                MAX({peak}) AS peak
            FROM {table}
            WHERE ts >= ? AND ts < ?
        """

        with closing(self.dbConn._connect()) as conn:
            row = conn.execute(sql, (start, end)).fetchone()

        energy_kwh = round((row[0] or 0) / reportParams.WATT_SECONDS_PER_KWH, 4)
        return {
            "year": year,
            "start_date": start_date,
            "end_date": end_date - timedelta(days=1),
            "energy_kwh": energy_kwh,
            "total_cost": round(energy_kwh * reportParams.PRICE_PER_KILOWATT, 2),
            "price_type": reportParams.PRICE_TYPE,
            "seconds": row[1] or 0,
            "peak": row[2] or 0
        }
    
if __name__ == "__main__":
    from services.constructor import dbConn
    electricityCalculator = ElectricityCalculator(dbConn=dbConn)
    
    print(electricityCalculator.get_weekly_report(48, 2026))