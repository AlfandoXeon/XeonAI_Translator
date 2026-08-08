from datetime import datetime, date


def truncate(text: str, length: int = 90) -> str:
    text = " ".join(text.split())
    return text if len(text) <= length else text[: length - 1] + "…"


def _parse_dt(value: str) -> datetime:
    val = str(value).replace("Z", "+00:00")
    try:
        dt = datetime.fromisoformat(val)
        if dt.tzinfo is not None:
            dt = dt.astimezone()
        return dt
    except Exception:
        try:
            return datetime.strptime(str(value), "%Y-%m-%d %H:%M:%S")
        except Exception:
            return datetime.now()


def format_datetime(value: str) -> str:
    dt = _parse_dt(value)
    return dt.strftime("%d %b %Y • %H:%M")


def format_date_header(value: str) -> str:
    dt = _parse_dt(value)
    dt_date = dt.date()
    today = date.today()
    if dt_date == today:
        return f"Hari Ini • {dt.strftime('%d %b %Y')}"
    elif (today - dt_date).days == 1:
        return f"Kemarin • {dt.strftime('%d %b %Y')}"
    else:
        return dt.strftime("%d %B %Y")


def format_time_only(value: str) -> str:
    dt = _parse_dt(value)
    return dt.strftime("%H:%M")
