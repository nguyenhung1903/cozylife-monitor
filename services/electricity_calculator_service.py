
class ElectricityCalculator:
    def __init__(self, db_conn):
        self.db_conn = db_conn

    def get_weekly_report(self, week, year):
        pass

    def get_monthly_report(self, month, year):
        pass

    def get_yearly_report(self, year):
        pass
    
if __name__ == "__main__":
    from services.constructor import dbConn
    electricityCalculator = ElectricityCalculator(dbConn=dbConn)