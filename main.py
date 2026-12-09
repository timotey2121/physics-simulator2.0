import streamlit as st

import numpy as np

import pandas as pd

import matplotlib.pyplot as plt

from matplotlib.ticker import MultipleLocator

import streamlit.components.v1 as components

# =====================================

# НАСТРОЙКИ СТРАНИЦЫ

# =====================================

st.set_page_config(

    page_title="Physics Simulator 2.0",

    page_icon="🚀",

    layout="wide"

)

st.markdown("""

<style>

    .main-title {

        font-size: 38px;

        font-weight: 800;

        color: #2878df;

    }

    .subtitle {

        color: #888;

        font-size: 17px;

    }

    div[data-testid="stMetric"] {

        background: rgba(128,128,128,0.08);

        padding: 15px;

        border-radius: 12px;

    }

</style>

""", unsafe_allow_html=True)

st.markdown(

    '<div class="main-title">🚀 Physics Simulator 2.0</div>',

    unsafe_allow_html=True

)

st.markdown(

    '<div class="subtitle">Интерактивное моделирование механического движения тел</div>',

    unsafe_allow_html=True

)

st.write(

    "Изучай движение, проводи эксперименты "

    "и сравнивай физические характеристики."

)

# =====================================

# НАСТРОЙКИ ДВИЖЕНИЯ

# =====================================

st.sidebar.title("⚙️ Настройки эксперимента")

st.sidebar.header("🔵 Тело A")

mode1 = st.sidebar.selectbox(

    "Режим движения A",

    ["Равномерное", "Равноускоренное"]

)

x1 = st.sidebar.slider(

    "Начальная координата A (м)", -100, 100, 0

)

v1 = st.sidebar.slider(

    "Начальная скорость A (м/с)", -30, 30, 5

)

a1_input = st.sidebar.slider(

    "Ускорение A (м/с²)", -10, 10, 2,

    disabled=(mode1 == "Равномерное")

)

a1 = 0 if mode1 == "Равномерное" else a1_input

st.sidebar.divider()

st.sidebar.header("🟢 Тело B")

mode2 = st.sidebar.selectbox(

    "Режим движения B",

    ["Равномерное", "Равноускоренное"]

)

x2 = st.sidebar.slider(

    "Начальная координата B (м)", -100, 100, 20

)

v2 = st.sidebar.slider(

    "Начальная скорость B (м/с)", -30, 30, 2

)

a2_input = st.sidebar.slider(

    "Ускорение B (м/с²)", -10, 10, 1,

    disabled=(mode2 == "Равномерное")

)

a2 = 0 if mode2 == "Равномерное" else a2_input

st.sidebar.divider()

t_max = st.sidebar.slider(

    "Время моделирования (с)", 1, 30, 10

)

# =====================================

# ФИЗИЧЕСКИЕ РАСЧЁТЫ

# =====================================

t = np.linspace(0, t_max, 200)

# Координаты тел

s1 = x1 + v1 * t + 0.5 * a1 * t**2

s2 = x2 + v2 * t + 0.5 * a2 * t**2

# Скорости

speed1 = v1 + a1 * t

speed2 = v2 + a2 * t

# Ускорения

acceleration1 = np.full_like(t, a1)

acceleration2 = np.full_like(t, a2)

# Перемещения

displacement1 = s1 - x1

displacement2 = s2 - x2

# =====================================

# ПОИСК МОМЕНТА ВСТРЕЧИ

# =====================================

A = 0.5 * (a1 - a2)

B = v1 - v2

C = x1 - x2

meeting_time = None

epsilon = 1e-10

if abs(A) < epsilon:

    if abs(B) < epsilon:

        if abs(C) < epsilon:

            meeting_time = 0

    else:

        candidate = -C / B

        if -epsilon <= candidate <= t_max + epsilon:

            meeting_time = max(0, candidate)

else:

    discriminant = B**2 - 4 * A * C

    if discriminant >= 0:

        roots = [

            (-B - np.sqrt(discriminant)) / (2 * A),

            (-B + np.sqrt(discriminant)) / (2 * A)

        ]

        valid_roots = [

            r for r in roots

            if -epsilon <= r <= t_max + epsilon

        ]

        if valid_roots:

            meeting_time = max(0, min(valid_roots))

meeting_coordinate = None

if meeting_time is not None:

    meeting_coordinate = (

        x1 + v1 * meeting_time

        + 0.5 * a1 * meeting_time**2

    )

# =====================================

# ВКЛАДКИ

# =====================================

tab_sim, tab_theory, tab_practice = st.tabs([

    "🚀 Симулятор",

    "📚 Теория",

    "🧠 Практика"

])

# =====================================

# ВКЛАДКА 1. СИМУЛЯТОР

# =====================================

with tab_sim:

    st.header("📊 Результаты моделирования")

    c1, c2, c3 = st.columns(3)

    c1.metric("Перемещение A", f"{displacement1[-1]:.1f} м")

    c2.metric("Перемещение B", f"{displacement2[-1]:.1f} м")

    c3.metric("Время эксперимента", f"{t_max} с")

    c1, c2 = st.columns(2)

    c1.metric("Конечная скорость A", f"{speed1[-1]:.1f} м/с")

    c2.metric("Конечная скорость B", f"{speed2[-1]:.1f} м/с")

    st.subheader("Режимы движения")

    c1, c2 = st.columns(2)

    c1.info(

        f"🔵 Тело A: {mode1}\n\n"

        f"Начальная координата: {x1} м\n\n"

        f"Начальная скорость: {v1} м/с\n\n"

        f"Ускорение: {a1} м/с²"

    )

    c2.success(

        f"🟢 Тело B: {mode2}\n\n"

        f"Начальная координата: {x2} м\n\n"

        f"Начальная скорость: {v2} м/с\n\n"

        f"Ускорение: {a2} м/с²"

    )

    if meeting_time is not None:

        st.success(

            f"🤝 Тела встретятся через {meeting_time:.2f} с. "

            f"Координата встречи: {meeting_coordinate:.2f} м."

        )

    else:

        st.info("В заданный промежуток времени тела не встретятся.")

    # ---------------------------------

    # ТАБЛИЦА РЕЗУЛЬТАТОВ

    # ---------------------------------

    st.divider()

    st.subheader("📋 Таблица результатов")

    sample_t = st.slider(

        "Выбери момент времени (с)",

        min_value=0.0,

        max_value=float(t_max),

        value=0.0,

        step=0.5

    )

    coordinate1 = x1 + v1 * sample_t + 0.5 * a1 * sample_t**2

    coordinate2 = x2 + v2 * sample_t + 0.5 * a2 * sample_t**2

    current_speed1 = v1 + a1 * sample_t

    current_speed2 = v2 + a2 * sample_t

    results = pd.DataFrame({

        "Характеристика": [

            "Координата (м)",

            "Скорость (м/с)",

            "Ускорение (м/с²)"

        ],

        "Тело A": [

            round(coordinate1, 2),

            round(current_speed1, 2),

            a1

        ],

        "Тело B": [

            round(coordinate2, 2),

            round(current_speed2, 2),

            a2

        ]

    })

    st.dataframe(

        results,

        use_container_width=True,

        hide_index=True

    )

    # ---------------------------------

    # АНИМАЦИЯ

    # ---------------------------------

    st.divider()

    st.subheader("🎬 Анимация движения двух тел")

    meeting_value = (

        meeting_time if meeting_time is not None else -1

    )

    animation_html = """

    <!DOCTYPE html>

    <html>

    <head>

    <style>

    body {

        font-family: Arial, sans-serif;

        margin: 0;

        color: #333;

    }

    canvas {

        width: 100%;

        max-width: 900px;

        background: #f5f7fb;

        border-radius: 12px;

    }

    button {

        padding: 10px 18px;

        margin: 10px 5px 0 0;

        border: none;

        border-radius: 8px;

        background: #2878df;

        color: white;

        cursor: pointer;

    }

    #info {

        font-weight: bold;

        margin-top: 12px;

    }

    </style>

    </head>

    <body>

    <canvas id="graph" width="900" height="460"></canvas>

    <br>

    <button onclick="startAnimation()">▶ Запустить</button>

    <button onclick="pauseAnimation()">Ⅱ Пауза</button>

    <button onclick="resetAnimation()">↻ Сначала</button>

    <div id="info">Время: 0.0 с</div>

    <script>

    (function() {

        const x1 = __X1__;

        const v1 = __V1__;

        const a1 = __A1__;

        const x2 = __X2__;

        const v2 = __V2__;

        const a2 = __A2__;

        const duration = __DURATION__;

        const meetingTime = __MEETING__;

        const canvas = document.getElementById("graph");

        const ctx = canvas.getContext("2d");

        const info = document.getElementById("info");

        const L = 80;

        const R = 35;

        const T = 35;

        const B = 65;

        const W = canvas.width - L - R;

        const H = canvas.height - T - B;

        const end1 = x1 + v1 * duration + 0.5 * a1 * duration ** 2;

        const end2 = x2 + v2 * duration + 0.5 * a2 * duration ** 2;

        const rawMin = Math.min(x1, x2, end1, end2);

        const rawMax = Math.max(x1, x2, end1, end2);

        // Границы шкалы координат округляем до десятков
        const margin = Math.max((rawMax - rawMin) * 0.05, 10);
        const minS = Math.floor((rawMin - margin) / 10) * 10;
        const maxS = Math.ceil((rawMax + margin) / 10) * 10;

        // Шаг шкалы всегда кратен 10 метрам
        const coordinateStep = Math.max(
            10,
            Math.ceil((maxS - minS) / 8 / 10) * 10
        );

        let time = 0;

        let running = false;

        let last = null;

        let frameId = null;

        function X(t) {

            return L + t / duration * W;

        }

        function Y(s) {

            return T + H - (s - minS) / (maxS - minS) * H;

        }

        function drawCurve(v, a, start, color) {

            ctx.strokeStyle = color;

            ctx.lineWidth = 4;

            ctx.beginPath();

            for (let i = 0; i <= 150; i++) {

                const t = duration * i / 150;

                const s = start + v * t + 0.5 * a * t * t;

                if (i === 0) {

                    ctx.moveTo(X(t), Y(s));

                } else {

                    ctx.lineTo(X(t), Y(s));

                }

            }

            ctx.stroke();

        }

        function draw() {

            ctx.clearRect(0, 0, canvas.width, canvas.height);

            // Вертикальные линии сетки по времени
        ctx.strokeStyle = "#dce2eb";
        ctx.lineWidth = 1;

        for (let i = 0; i <= 5; i++) {
            const gx = L + W * i / 5;
            ctx.beginPath();
            ctx.moveTo(gx, T);
            ctx.lineTo(gx, T + H);
            ctx.stroke();
        }

        // Горизонтальные линии сетки по координате
        for (
            let coordinate = Math.ceil(minS / coordinateStep) * coordinateStep;
            coordinate <= maxS;
            coordinate += coordinateStep
        ) {
            const gy = Y(coordinate);
            ctx.beginPath();
            ctx.moveTo(L, gy);
            ctx.lineTo(L + W, gy);
            ctx.stroke();
        }

        ctx.strokeStyle = "#333";

            ctx.lineWidth = 2;

            ctx.beginPath();

            ctx.moveTo(L, T);

            ctx.lineTo(L, T + H);

            ctx.lineTo(L + W, T + H);

            ctx.stroke();

            ctx.fillStyle = "#333";

            ctx.font = "14px Arial";

            ctx.fillText("Координата (м)", 8, 20);

            ctx.fillText("Время (с)", 810, 450);

            // Подписи времени
        for (let i = 0; i <= 5; i++) {
            ctx.fillText(
                (duration * i / 5).toFixed(0),
                L + W * i / 5 - 5,
                T + H + 22
            );
        }

        // Подписи координат — значения, кратные 10
        for (
            let coordinate = Math.ceil(minS / coordinateStep) * coordinateStep;
            coordinate <= maxS;
            coordinate += coordinateStep
        ) {
            ctx.fillText(
                coordinate.toFixed(0),
                25,
                Y(coordinate) + 5
            );
        }

        drawCurve(v1, a1, x1, "#2878df");

            drawCurve(v2, a2, x2, "#16a36a");

            if (meetingTime >= 0) {

                const meetingS = x1

                    + v1 * meetingTime

                    + 0.5 * a1 * meetingTime ** 2;

                ctx.strokeStyle = "#e5a000";

                ctx.setLineDash([6, 5]);

                ctx.lineWidth = 2;

                ctx.beginPath();

                ctx.moveTo(X(meetingTime), T);

                ctx.lineTo(X(meetingTime), T + H);

                ctx.stroke();

                ctx.setLineDash([]);

                ctx.fillStyle = "#b87900";

                ctx.fillText("Встреча", X(meetingTime) + 5, T + 15);

                ctx.beginPath();

                ctx.arc(X(meetingTime), Y(meetingS), 7, 0, Math.PI * 2);

                ctx.fill();

            }

            const s1 = x1 + v1 * time + 0.5 * a1 * time ** 2;

            const s2 = x2 + v2 * time + 0.5 * a2 * time ** 2;

            ctx.fillStyle = "#2878df";

            ctx.beginPath();

            ctx.arc(X(time), Y(s1), 10, 0, Math.PI * 2);

            ctx.fill();

            ctx.fillStyle = "#16a36a";

            ctx.beginPath();

            ctx.arc(X(time), Y(s2), 10, 0, Math.PI * 2);

            ctx.fill();

            info.textContent =

                "Время: " + time.toFixed(1) +

                " с | Координата A: " + s1.toFixed(1) +

                " м | Координата B: " + s2.toFixed(1) + " м";

        }

        function animate(timestamp) {

            if (!running) return;

            if (last !== null) {

                time += (timestamp - last) / 1000;

            }

            last = timestamp;

            time = Math.min(time, duration);

            draw();

            if (time < duration) {

                frameId = requestAnimationFrame(animate);

            } else {

                running = false;

            }

        }

        window.startAnimation = function() {

            if (time >= duration) {

                window.resetAnimation();

            }

            if (running) return;

            running = true;

            last = null;

            frameId = requestAnimationFrame(animate);

        };

        window.pauseAnimation = function() {

            running = false;

            if (frameId !== null) {

                cancelAnimationFrame(frameId);

            }

        };

        window.resetAnimation = function() {

            running = false;

            if (frameId !== null) {

                cancelAnimationFrame(frameId);

            }

            time = 0;

            last = null;

            draw();

        };

        draw();

    })();

    </script>

    </body>

    </html>

    """

    animation_html = (

        animation_html

        .replace("__X1__", str(x1))

        .replace("__V1__", str(v1))

        .replace("__A1__", str(a1))

        .replace("__X2__", str(x2))

        .replace("__V2__", str(v2))

        .replace("__A2__", str(a2))

        .replace("__DURATION__", str(t_max))

        .replace("__MEETING__", str(meeting_value))

    )

    components.html(

        animation_html,

        height=550,

        scrolling=False

    )

    # ---------------------------------

    # ГРАФИКИ

    # ---------------------------------

    st.divider()

    st.subheader("📈 Графики физических характеристик")

    fig, ax = plt.subplots(1, 3, figsize=(17, 4))

    ax[0].plot(t, speed1, label="Тело A")

    ax[0].plot(t, speed2, label="Тело B")

    ax[0].set_title("Скорость от времени")

    ax[0].set_xlabel("Время (с)")

    ax[0].set_ylabel("Скорость (м/с)")

    ax[0].legend()

    ax[0].grid()

    ax[1].plot(t, s1, label="Тело A")

    ax[1].plot(t, s2, label="Тело B")

    ax[1].set_title("Координата от времени")

    ax[1].set_xlabel("Время (с)")

    ax[1].set_ylabel("Координата (м)")

    ax[1].yaxis.set_major_locator(MultipleLocator(5))

    if meeting_time is not None:

        ax[1].scatter(

            [meeting_time],

            [meeting_coordinate],

            color="orange",

            s=80,

            zorder=5,

            label="Встреча"

        )

    ax[1].legend()

    ax[1].grid()

    ax[2].plot(t, acceleration1, label="Тело A")

    ax[2].plot(t, acceleration2, label="Тело B")

    ax[2].set_title("Ускорение от времени")

    ax[2].set_xlabel("Время (с)")

    ax[2].set_ylabel("Ускорение (м/с²)")

    ax[2].legend()

    ax[2].grid()

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)

# =====================================

# ВКЛАДКА 2. ТЕОРИЯ

# =====================================

with tab_theory:

    st.header("📚 Теоретические сведения")

    st.subheader("1. Равномерное движение")

    st.write(

        "Равномерное движение — это движение, при котором "

        "тело за равные промежутки времени проходит одинаковые пути."

    )

    st.latex(r"x = x_0 + vt")

    st.latex(r"v = const")

    st.latex(r"a = 0")

    st.subheader("2. Равноускоренное движение")

    st.write(

        "Равноускоренное движение — это движение, при котором "

        "скорость тела за равные промежутки времени изменяется одинаково."

    )

    st.latex(r"x = x_0 + v_0t + **\f**rac{at^2}{2}")

    st.latex(r"v = v_0 + at")

    st.latex(r"a = const")

    st.subheader("3. Отрицательная скорость и ускорение")

    st.write(

        "Скорость и ускорение могут иметь как положительные, "

        "так и отрицательные значения. Знак показывает направление "

        "физической величины относительно выбранной координатной оси."

    )

    st.info(

        "Отрицательная скорость означает движение в отрицательном "

        "направлении оси. Отрицательное ускорение направлено в "

        "отрицательную сторону оси. Если скорость и ускорение имеют "

        "одинаковые знаки, модуль скорости увеличивается. "

        "Если знаки разные — модуль скорости уменьшается."

    )

    st.subheader("4. Основные физические величины")

    theory_table = pd.DataFrame({

        "Величина": [

            "Координата",

            "Начальная координата",

            "Скорость",

            "Ускорение",

            "Время"

        ],

        "Обозначение": [

            "x",

            "x₀",

            "v",

            "a",

            "t"

        ],

        "Единица измерения": [

            "метр (м)",

            "метр (м)",

            "м/с",

            "м/с²",

            "секунда (с)"

        ]

    })

    st.dataframe(

        theory_table,

        use_container_width=True,

        hide_index=True

    )

    st.subheader("5. Как работает симулятор")

    st.write("""

    1. Пользователь задаёт начальные координаты и параметры движения.

    2. Программа рассчитывает координаты и скорости тел.

    3. Строятся графики физических зависимостей.

    4. Анимация показывает движение тел.

    5. Алгоритм определяет, встретятся ли тела.

    """)

# =====================================

# ВКЛАДКА 3. ПРАКТИКА

# =====================================

with tab_practice:

    st.header("🧠 Проверка знаний")

    st.write("Ответь на пять вопросов по механическому движению.")

    questions = [

        {

            "question": "1. Что характеризует скорость?",

            "options": [

                "Изменение координаты за единицу времени",

                "Изменение массы тела",

                "Силу взаимодействия тел"

            ],

            "answer": "Изменение координаты за единицу времени"

        },

        {

            "question": "2. Чему равно ускорение при равномерном движении?",

            "options": [

                "10 м/с²",

                "0 м/с²",

                "1 м/с²"

            ],

            "answer": "0 м/с²"

        },

        {

            "question": "3. Какая формула описывает скорость при равноускоренном движении?",

            "options": [

                "v = v₀ + at",

                "v = s / t²",

                "v = at²"

            ],

            "answer": "v = v₀ + at"

        },

        {

            "question": "4. В каких единицах измеряется ускорение?",

            "options": [

                "м/с",

                "метр",

                "м/с²"

            ],

            "answer": "м/с²"

        },

        {

            "question": "5. Как выглядит график ускорения при постоянном ускорении?",

            "options": [

                "Горизонтальная прямая",

                "Парабола",

                "Окружность"

            ],

            "answer": "Горизонтальная прямая"

        }

    ]

    with st.form("physics_quiz"):

        answers = []

        for i, question in enumerate(questions):

            answer = st.radio(

                question["question"],

                question["options"],

                key=f"question_{i}"

            )

            answers.append(answer)

            st.divider()

        submitted = st.form_submit_button(

            "Проверить ответы",

            use_container_width=True

        )

    if submitted:

        score = 0

        for i, question in enumerate(questions):

            if answers[i] == question["answer"]:

                score += 1

        st.subheader("Результат теста")

        st.metric(

            "Правильных ответов",

            f"{score} из {len(questions)}"

        )

        if score == 5:

            st.success("Отличный результат! Все ответы правильные.")

        elif score >= 3:

            st.info("Хороший результат! Повтори темы, в которых ошибся.")

        else:

            st.warning("Стоит ещё раз изучить теоретический материал.")

        with st.expander("Посмотреть правильные ответы"):

            for question in questions:

                st.write(f"**{question['question']}**")

                st.write(f"Правильный ответ: {question['answer']}")

# =====================================

# ПОДВАЛ

# =====================================

st.divider()

st.caption(

    "Physics Simulator 2.0 | Учебный проект по физике и информатике"

)

