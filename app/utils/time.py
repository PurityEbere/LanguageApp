from datetime import datetime, timezone
import pytz

def get_utc_now() -> datetime:
    """Get current UTC time"""
    return datetime.now(timezone.utc)

def convert_to_timezone(dt: datetime, tz_string: str) -> datetime:
    """Convert datetime to specific timezone"""
    tz = pytz.timezone(tz_string)
    return dt.astimezone(tz)

def format_datetime(dt: datetime, format_string: str = "%Y-%m-%d %H:%M:%S") -> str:
    """Format datetime to string"""
    return dt.strftime(format_string)

def is_same_day(dt1: datetime, dt2: datetime) -> bool:
    """Check if two datetimes are on the same day"""
    return dt1.date() == dt2.date()

def days_between(dt1: datetime, dt2: datetime) -> int:
    """Calculate days between two datetimes"""
    return abs((dt2.date() - dt1.date()).days)

def seconds_to_minutes(seconds: int) -> int:
    """Convert seconds to minutes"""
    return seconds // 60

def minutes_to_hours(minutes: int) -> float:
    """Convert minutes to hours"""
    return minutes / 60