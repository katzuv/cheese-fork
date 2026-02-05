#!/usr/bin/env python3
import sys, re
from datetime import datetime as dt
try:
    import requests as rq
    resp = rq.get("https://www.admin.technion.ac.il/dpcalendar/Student.ics", timeout=25)
    found, active, title, when = [], False, "", ""
    for line in resp.text.split('\n'):
        stripped = line.strip()
        if 'BEGIN:VEVENT' in stripped: active, title, when = True, "", ""
        elif 'END:VEVENT' in stripped:
            if active and title and when:
                for phrase in ["אין לימודים", "אין פעילות"]:
                    if phrase in title:
                        found.append(when)
                        break
            active = False
        elif active:
            if stripped.startswith('SUMMARY:'): title = stripped[8:]
            elif stripped.startswith('DTSTART'):
                match = re.search(r':(\d{8})', stripped)
                if match: when = match.group(1)
    
    manual = []
    try:
        with open('break-days.js') as f:
            content = f.read()
            match = re.search(r'manual:\s*\[([^\]]*)\]', content)
            if match:
                vals = match.group(1)
                manual = [m.group(1) for m in re.finditer(r"['\"](\d{8})['\"]", vals)]
    except Exception as e:
        print(f"Note: Could not read manual dates from existing file: {e}")
    
    with open('break-days.js', 'w') as out:
        out.write(f"// Technion break dates cache\n")
        out.write(f"// eslint-disable-next-line no-unused-vars\n")
        out.write(f"var breakDays = {{ts: '{dt.now().isoformat()}', list: {sorted(set(found))}, manual: {manual}}};\n")
    print(f"Saved {len(found)} break dates")
except Exception as ex:
    print(f"Issue: {ex}")
    sys.exit(0)
