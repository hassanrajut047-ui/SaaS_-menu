import sys, os
# ensure project root is on path when running from scripts/ directory
ROOT = os.path.dirname(os.path.dirname(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from app import app

with app.test_client() as c:
    r = c.get('/api/sukkur-bbq/menu')
    print('API /api/sukkur-bbq/menu status:', r.status_code)
    try:
        data = r.get_json()
        print('API keys:', list(data.keys()))
        print('Sample menu item:', data.get('menu', [])[0])
    except Exception as e:
        print('Could not parse JSON:', e)

    r2 = c.get('/sukkur-bbq')
    print('Page /sukkur-bbq status:', r2.status_code)
    text = r2.get_data(as_text=True)
    print('Page contains restaurant name:', 'Sukkur BBQ' in text)
