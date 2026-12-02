
from datetime import datetime
from unittest.mock import patch

from services.constructor import schedulerService


def test_weekly():
    print("Testing weekly report...")

    # December 4, 2026 -> Previous week: Week 48, 2026
    mock_time = datetime(2026, 12, 4, 12, 0, 0)

    with patch("services.scheduler_service.datetime") as mock_datetime:
        mock_datetime.now.return_value = mock_time
        schedulerService.weekly_task()

    print("Weekly report sent. Check Discord!")


def test_monthly():
    print("Testing monthly report...")

    # December 4, 2026 -> Previous month: November 2026
    mock_time = datetime(2026, 12, 4, 12, 0, 0)

    with patch("services.scheduler_service.datetime") as mock_datetime:
        mock_datetime.now.return_value = mock_time
        schedulerService.monthly_task()

    print("Monthly report sent. Check Discord!")


def test_yearly():
    print("Testing yearly report...")

    # January 1, 2027 -> Previous year: 2026
    mock_time = datetime(2027, 1, 1, 12, 0, 0)

    with patch("services.scheduler_service.datetime") as mock_datetime:
        mock_datetime.now.return_value = mock_time
        schedulerService.yearly_task()

    print("Yearly report sent. Check Discord!")


if __name__ == "__main__":
    test_weekly()
    test_monthly()
    test_yearly()
