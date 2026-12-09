import re
import json
from collections import Counter
from typing import Any, Dict, List


LOG_PATTERN = re.compile(
    r'(?P<date>\d{4}-\d{2}-\d{2})\s+'
    r'(?P<time>\d{2}:\d{2}:\d{2})\s+'
    r'(?P<level>[A-Z]+)\s+'
    r'(?P<message>.*)'
)

IP_PATTERN = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')


def parse_log(logs: str) -> List[Dict[str, str]]:
    """лог-рядки у структуровані словники"""
    return [match.groupdict() for match in LOG_PATTERN.finditer(logs)]


def find_ips(logs: str) -> List[str]:
    """знаходить усі ip в лог файлі"""
    return [match.group() for match in IP_PATTERN.finditer(logs)]


def count_levels(parsed_logs: List[Dict[str, str]]) -> Dict[str, int]:
    """підраховує кількість повідомлень кожного рівня логування"""
    return dict(Counter(log['level'] for log in parsed_logs))


def filter_by_levels(parsed_logs: List[Dict[str, str]], levels: tuple[str, ...]) -> List[str]:
    """повертає повідомлення з конкретним рівнем логування"""
    return [
        f"{log['date']} {log['time']} - {log['message']}"
        for log in parsed_logs
        if log['level'] in levels
    ]


def messages_on_date(parsed_logs: List[Dict[str, str]], target_date: str) -> List[str]:
    """повертає всі повідомлення за конкретну дату"""
    return [log['message'] for log in parsed_logs if log['date'] == target_date]


def build_report (logs: str, target_date: str = '2026-12-03') -> Dict[str, Any]:
    """повний звіт логів"""
    parsed_logs = parse_log(logs)
    return {
        "total_logs": len(parsed_logs),
        "ip_addresses": find_ips(logs),
        "level_counts": count_levels(parsed_logs),
        "errors_and_criticals": filter_by_levels(parsed_logs, ('ERROR', 'CRITICAL')),
        f"messages_on_{target_date}": messages_on_date(parsed_logs, target_date),
    }


if __name__ == '__main__':
    log_content = (
        "2026-12-03 08:15:23 INFO User admin logged in from 192.168.1.10\n"
        "2026-12-03 08:16:01 ERROR Database connection failed\n"
        "2026-12-03 08:17:45 WARNING Disk space is low\n"
        "2026-12-03 08:18:10 INFO User john logged in from 10.0.0.5\n"
        "2026-12-03 08:19:33 CRITICAL Server is unavailable\n"
        "2026-12-03 08:20:15 ERROR API request failed\n"
        "2026-12-03 08:21:10 DEBUG Cache was cleared"
    )

    with open('application.log', 'w', encoding='utf-8') as f:
        f.write(log_content)

    with open('application.log', 'r', encoding='utf-8') as f:
        logs = f.read()

    report = build_report(logs)

    with open('logs_report.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=4, ensure_ascii=False)

    print("аналіз логів завершено")