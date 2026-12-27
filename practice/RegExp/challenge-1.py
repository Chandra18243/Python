import re

log_data = """
2026-06-06 10:15:20 INFO User connected from 192.168.1.10
2026-06-06 10:20:35 ERROR Failed login from 10.0.0.25
2026-06-06 10:25:10 INFO Request received from 172.16.5.100
"""

#RE= (\d4-d2-d2).*?((?:"\d{1,3}\.){3}\d{1,3})
pattern = r"(\d{4}-\d{2}-\d{2}).*?((?:\d{1,3}\.){3}\d{1,3})"
match = re.findall(pattern, log_data)
print(match)
