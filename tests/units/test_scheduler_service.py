from datetime import datetime
from unittest.mock import Mock

import services.scheduler_service as scheduler_module
from services.scheduler_service import SchedulerService


def create_service():
    """Create SchedulerService without running its constructor."""
    service = SchedulerService.__new__(SchedulerService)

    service.log = Mock()
    service.electricityCalculator = Mock()
    service.discordBot = Mock()

    return service


def mock_current_time(monkeypatch, year, month, day):
    fixed_time = datetime(year, month, day, 12, 0, 0)

    mocked_datetime = Mock()
    mocked_datetime.now.return_value = fixed_time

    monkeypatch.setattr(
        scheduler_module,
        "datetime",
        mocked_datetime
    )


def test_weekly_task_previous_week(monkeypatch):
    service = create_service()
    report = {"week": 53, "year": 2026}

    # Current date: January 4, 2027 (ISO week 1)
    mock_current_time(monkeypatch, 2027, 1, 4)

    service.electricityCalculator.get_weekly_report.return_value = report

    service.weekly_task()

    service.electricityCalculator.get_weekly_report.assert_called_once_with(
        week=53,
        year=2026
    )

    service.discordBot.notify_electricity_report.assert_called_once_with(
        report=report,
        report_type=scheduler_module.reportParams.REPORT_TYPES.WEEKLY
    )


def test_monthly_task_previous_month(monkeypatch):
    service = create_service()
    report = {"month": 12, "year": 2026}

    # Current date: January 15, 2027
    mock_current_time(monkeypatch, 2027, 1, 15)

    service.electricityCalculator.get_monthly_report.return_value = report

    service.monthly_task()

    service.electricityCalculator.get_monthly_report.assert_called_once_with(
        month=12,
        year=2026
    )

    service.discordBot.notify_electricity_report.assert_called_once_with(
        report=report,
        report_type=scheduler_module.reportParams.REPORT_TYPES.MONTHLY
    )


def test_yearly_task_previous_year(monkeypatch):
    service = create_service()
    report = {"year": 2026}

    # Current date: January 1, 2027
    mock_current_time(monkeypatch, 2027, 1, 1)

    service.electricityCalculator.get_yearly_report.return_value = report

    service.yearly_task()

    service.electricityCalculator.get_yearly_report.assert_called_once_with(
        year=2026
    )

    service.discordBot.notify_electricity_report.assert_called_once_with(
        report=report,
        report_type=scheduler_module.reportParams.REPORT_TYPES.YEARLY
    )