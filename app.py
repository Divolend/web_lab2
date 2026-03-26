import re
from flask import Flask, render_template, request, make_response

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/url_params')
def url_params():
    return render_template('url_params.html', params=request.args)


@app.route('/headers')
def headers():
    return render_template('headers.html', headers=request.headers)


@app.route('/cookies')
def cookies():
    return render_template('cookies.html', cookies=request.cookies)


@app.route('/set_cookie')
def set_cookie():
    resp = make_response(render_template('cookies.html', cookies=request.cookies))
    name = request.args.get('name', '')
    value = request.args.get('value', '')
    if name:
        resp.set_cookie(name, value)
    return resp


@app.route('/login', methods=['GET', 'POST'])
def login():
    form_data = None
    if request.method == 'POST':
        form_data = {
            'login': request.form.get('login', ''),
            'password': request.form.get('password', '')
        }
    return render_template('login.html', form_data=form_data)


@app.route('/phone', methods=['GET', 'POST'])
def phone():
    error = None
    formatted = None
    phone_value = ''

    if request.method == 'POST':
        phone_value = request.form.get('phone', '')
        allowed = set('0123456789 ()-.+')

        if not all(c in allowed for c in phone_value):
            error = 'Недопустимый ввод. В номере телефона встречаются недопустимые символы.'
        else:
            digits = re.sub(r'\D', '', phone_value)
            starts_with_plus7 = phone_value.strip().startswith('+7')

            if starts_with_plus7 or (digits and digits[0] == '8'):
                if len(digits) != 11:
                    error = 'Недопустимый ввод. Неверное количество цифр.'
                else:
                    digits = '8' + digits[1:]
            else:
                if len(digits) != 10:
                    error = 'Недопустимый ввод. Неверное количество цифр.'
                else:
                    digits = '8' + digits

            if not error:
                formatted = f'{digits[0]}-{digits[1:4]}-{digits[4:7]}-{digits[7:9]}-{digits[9:11]}'

    return render_template('phone.html', error=error, formatted=formatted, phone_value=phone_value)


if __name__ == '__main__':
    app.run(debug=True)
