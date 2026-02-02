import sys, os
# ensure project root is on path when running from scripts/ directory
ROOT = os.path.dirname(os.path.dirname(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from analytics import init_db, record_scan, record_click, get_monthly_summary

init_db()
# seed some events
record_scan('sukkur-bbq')
record_click('sukkur-bbq', 1)
record_click('sukkur-bbq', 1)
record_click('sukkur-bbq', 0)

report = get_monthly_summary('sukkur-bbq')
print('scans', report['scans'])
print('clicks', report['clicks'])
print('top', report['top_items'])
