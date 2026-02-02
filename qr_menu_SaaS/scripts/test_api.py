from app import app

with app.test_client() as c:
    r = c.get('/api/sukkur-bbq/menu')
    print('status', r.status_code)
    print('json keys', list(r.get_json().keys()))
    # print sample item
    menu = r.get_json().get('menu', [])
    print('first item:', menu[0] if menu else 'none')
