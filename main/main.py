from flask import Flask, render_template, redirect, flash, url_for, request
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from data.users import User
from loginform import LoginForm, RegistrationForm
from data import db_session
from datetime import datetime
from flask import session
from data.record import Record
#lp67gh2345@gmail.com
#Vlad10112008

# Сначала создаем экземпляр Flask приложения
app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'

# Инициализируем базу данных
db_session.global_init("db/blogs.db")

login_manager = LoginManager()
login_manager.init_app(app)  # Теперь app существует и имеет after_request


@app.route('/leaders')
def leaders():
    db_sess = db_session.create_session()
    # Сортируем по времени в секундах (чем меньше - тем лучше)
    leaders_list = db_sess.query(Record).order_by(Record.score.asc()).limit(10).all()
    return render_template('leaders.html', leaders=leaders_list)


@login_manager.user_loader
def load_user(user_id):
    db_sess = db_session.create_session()
    return db_sess.query(User).get(user_id)

@app.route('/')
def index():
    return render_template('registration.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        db_sess = db_session.create_session()
        user = db_sess.query(User).filter(User.email == form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            return redirect(url_for('start'))
        return render_template('login.html',
                            message="Неправильный логин или пароль",
                            form=form)
    return render_template('login.html', title='Авторизация', form=form)


@app.route('/register', methods=['GET', 'POST'])
def register():
    form_register = RegistrationForm()
    db_sess = db_session.create_session()

    if form_register.validate_on_submit():
        existing_user = db_sess.query(User).filter(
            (User.email == form_register.email.data),
            (User.username == form_register.username.data)
        ).first()

        if existing_user:
            flash('Пользователь с таким email или именем уже существует', 'danger')
            return redirect('/register')

        user = User()
        user.username = form_register.username.data
        user.email = form_register.email.data
        user.set_password(form_register.password.data)  # Хешируем пароль
        db_sess.add(user)
        db_sess.commit()
        flash('Вы успешно зарегистрировались!', 'success')
        return redirect(url_for('start'))

    return render_template('register.html', register=form_register)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect("/")


@app.route('/start')
def start():
    return render_template('start.html')


@app.route('/next_page')
def next_page():
    session['quest_start'] = datetime.now().isoformat()  # Записываем время начала
    return redirect(url_for('first_question'))  # Перенаправляем на первый вопрос

@app.route('/first_question', methods=['GET', 'POST'])
def first_question():
    if request.method == 'POST':
        q1 = request.form.get('q1', '').strip().lower()
        q2 = request.form.get('q2', '').strip()
        q3 = request.form.get('q3', '').strip()
        print(q1)
        print(q2)
        print(q3)
        correct_answers = {
            'q1': ['1915'],
            'q2': ['Русь'],
            'q3': ['Москвы', 'Москва']
        }

        if (
            q1 in correct_answers['q1'] and
            q2 in correct_answers['q2'] and
            q3 in correct_answers['q3']
        ):
            return redirect(url_for('second_question'))  # Следующая страница
        else:
            return render_template('first_question.html', error="Неправильные ответы. Попробуй ещё раз!")

    return render_template('first_question.html')


@app.route('/second_question', methods=['GET', 'POST'])
def second_question():
    if request.method == 'POST':
        q1 = request.form.get('q1', '').strip()
        q2 = request.form.get('q2', '').strip()
        q3 = request.form.get('q3', '').strip()

        correct_answers = {
            'q1': ['Столетний юбилей'],
            'q2': ['А.С.Чаркин'],
            'q3': ['Белый Карельский мрамор']
        }

        if (
            q1 in correct_answers['q1'] and
            q2 in correct_answers['q2'] and
            q3 in correct_answers['q3']
        ):
            return redirect(url_for('three_question'))  # Следующая страница
        else:
            return render_template('second_question.html', error="Неправильные ответы. Попробуй ещё раз!")

    return render_template('second_question.html')


@app.route('/three_question', methods=['GET', 'POST'])
def three_question():
    if request.method == 'POST':
        q1 = request.form.get('q1', '').strip()
        q2 = request.form.get('q2', '').strip()
        q3 = request.form.get('q3', '').strip()

        correct_answers = {
            'q1': ['Дама с лорнетом'],
            'q2': ['Религиозная'],
            'q3': ['Поэтов из крестьян']
        }

        if (
            q1 in correct_answers['q1'] and
            q2 in correct_answers['q2'] and
            q3 in correct_answers['q3']
        ):
            return redirect(url_for('four_question'))  # Следующая страница
        else:
            return render_template('three_question.html', error="Неправильные ответы. Попробуй ещё раз!")

    return render_template('three_question.html')


@app.route('/four_question', methods=['GET', 'POST'])
def four_question():
    if request.method == 'POST':
        q1 = request.form.get('q1', '').strip()
        q2 = request.form.get('q2', '').strip()
        q3 = request.form.get('q3', '').strip()

        correct_answers = {
            'q1': ['Рязанских'],
            'q2': ['Зал офицерского собрания (армии и флота)'],
            'q3': ['Ивнев', 'Струве', 'Ляндау']
        }

        if (
            q1 in correct_answers['q1'] and
            q2 in correct_answers['q2'] and
            q3 in correct_answers['q3']
        ):
            return redirect(url_for('five_question'))  # Следующая страница
        else:
            return render_template('four_question.html', error="Неправильные ответы. Попробуй ещё раз!")

    return render_template('four_question.html')


@app.route('/five_question', methods=['GET', 'POST'])
def five_question():
    if request.method == 'POST':
        q1 = request.form.get('q1', '').strip()
        q2 = request.form.get('q2', '').strip()
        q3 = request.form.get('q3', '').strip()

        correct_answers = {
            'q1': ['Татьяна'],
            'q2': ['Дело народа'],
            'q3': ['1917']
        }

        if (
            q1 in correct_answers['q1'] and
            q2 in correct_answers['q2'] and
            q3 in correct_answers['q3']
        ):
            return redirect(url_for('finish_quest'))  # Следующая страница
        else:
            return render_template('five_question.html', error="Неправильные ответы. Попробуй ещё раз!")

    return render_template('five_question.html')


@app.route('/finish_quest')
def finish_quest():
    if 'quest_start' not in session:
        return redirect(url_for('start'))

    if not current_user.is_authenticated:
        flash('Для сохранения результатов войдите в систему', 'warning')
        return redirect(url_for('login'))

    start_time = datetime.fromisoformat(session['quest_start'])
    quest_duration = datetime.now() - start_time
    total_seconds = quest_duration.seconds  # Полное время в секундах

    db_sess = db_session.create_session()
    # В роуте finish_quest:
    record = Record(
        username=current_user.username,
        score=total_seconds,  # Только секунды
        modified_date=datetime.now()
    )
    db_sess.add(record)
    db_sess.commit()

    session.pop('quest_start', None)

    # Форматируем для отображения
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    return render_template('finish.html',
                            time=time_str,
                            record=record)



if __name__ == '__main__':
    app.run(port=8080, host='127.0.0.1')