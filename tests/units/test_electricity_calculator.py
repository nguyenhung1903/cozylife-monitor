from services.electricity_calculator_service import ElectricityCalculator
from services.constructor import dbConn

def test_weekly_report():
    calculator = ElectricityCalculator(dbConn=dbConn)
    result = calculator.get_weekly_report(47, 2026)

    print("\nWeekly report:")
    print(result)

    assert result is not None
    assert result["week"] == 47
    assert result["year"] == 2026
    assert result["energy_kwh"] >= 0
    assert result["total_cost"] >= 0
    assert result["price_type"] != None
    assert result["seconds"] >= 0
    assert result["peak"] >= 0

def test_monthly_report():
    calculator = ElectricityCalculator(dbConn=dbConn)
    result = calculator.get_monthly_report(11, 2026)

    print("\nMonthly report:")
    print(result)

    assert result is not None
    assert result["month"] == 11
    assert result["year"] == 2026
    assert result["energy_kwh"] >= 0
    assert result["total_cost"] >= 0
    assert result["price_type"] != None
    assert result["seconds"] >= 0
    assert result["peak"] >= 0

def test_yearly_report():
    calculator = ElectricityCalculator(dbConn=dbConn)
    result = calculator.get_yearly_report(2026)

    print("\nYearly report:")
    print(result)

    assert result is not None
    assert result["year"] == 2026
    assert result["energy_kwh"] >= 0
    assert result["total_cost"] >= 0
    assert result["price_type"] != None
    assert result["seconds"] >= 0
    assert result["peak"] >= 0