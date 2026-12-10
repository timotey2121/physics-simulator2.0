import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import streamlit.components.v1 as components

# =========================================================
# PHYSICS SIMULATOR 3.0
# Школьный интерактивный симулятор механического движения
# =========================================================

st.set_page_config(
    page_title="Physics Simulator 3.0",
    page_icon="🚀",
    layout="wide"
)

# ------------------------- ДИЗАЙН -------------------------

st.markdown("""
<style>
    .main-title {
        font-size: 40px;
        font-weight: 800;
        color: #2878df;
        letter-spacing: -1px;
    }
    .subtitle {
        color: #888;
        font-size: 16px;
        margin-bottom: 12px;
    }
    div[data-testid="stMetric"] {
        background: rgba(128,128,128,0.08);
        border: 1px solid rgba(128,128,128,0.10);
        padding: 14px;
        border-radius: 12px;
    }
    div[data-testid="stTabs"] button {
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🚀 Physics Simulator 3.0</div>',
            unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Интерактивное моделирование механического движения тел</div>',
    unsafe_allow_html=True
)
st.write(
    "Изменяй параметры, наблюдай за движением двух тел "
    "и изучай, как физические величины связаны между собой."
)

# ---------------------- ГОТОВЫЕ СЦЕНАРИИ ----------------------

SCENARIOS = {
    "Свои настройки": {
        "x1": 0, "v1": 5, "a1": 0,
        "x2": 30, "v2": 0, "a2": 0,
        "mode1": "Равномерное", "mode2": "Равномерное"
    },
    "Движение навстречу": {
        "x1": -30, "v1": 5, "a1": 0,
        "x2": 30, "v2": -3, "a2": 0,
        "mode1": "Равномерное", "mode2": "Равномерное"
    },
    "Догоняющее движение": {
        "x1": 0, "v1": 6, "a1": 0,
        "x2": 20, "v2": 2, "a2": 0,
        "mode1": "Равномерное", "mode2": "Равномерное"
    },
    "Разгон двух тел": {
        "x1": 0, "v1": 2, "a1": 1,
        "x2": 20, "v2": 1, "a2": 0.5,
        "mode1": "Равноускоренное", "mode2": "Равноускоренное"
    },
    "Тела не встречаются": {
        "x1": 0, "v1": 2, "a1": 0,
        "x2": 50, "v2": 2, "a2": 0,
        "mode1": "Равномерное", "mode2": "Равномерное"
    }
}

def apply_scenario():
    preset = SCENARIOS[st.session_state["scenario"]]
    for key in ["x1", "v1", "a1_input", "x2", "v2", "a2_input",
                "mode1", "mode2"]:
        source_key = "a1" if key == "a1_input" else (
            "a2" if key == "a2_input" else key
        )
        st.session_state[key] = preset[source_key]

# Initial widget values
initial = SCENARIOS["Свои настройки"]
for key, value in {
    "scenario": "Свои настройки",
    "x1": initial["x1"], "v1": initial["v1"],
    "a1_input": initial["a1"], "x2": initial["x2"],
    "v2": initial["v2"], "a2_input": initial["a2"],
    "mode1": initial["mode1"], "mode2": initial["mode2"]
}.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ------------------------- НАСТРОЙКИ -------------------------

st.sidebar.title("⚙️ Настройки эксперимента")
st.sidebar.subheader("🎯 Готовый сценарий")
st.sidebar.selectbox(
    "Выбери пример движения",
    list(SCENARIOS.keys()),
    key="scenario",
    on_change=apply_scenario
)
st.sidebar.caption(
    "Можно выбрать готовый пример или установить собственные параметры ниже."
)

st.sidebar.divider()
st.sidebar.header("🔵 Тело A")

st.sidebar.selectbox(
    "Режим движения A",
    ["Равномерное", "Равноускоренное"],
    key="mode1"
)
x1 = st.sidebar.slider(
    "Начальная координата A (м)", -100, 100, key="x1"
)
v1 = st.sidebar.slider(
    "Начальная скорость A (м/с)", -30, 30, key="v1"
)
a1_input = st.sidebar.slider(
    "Ускорение A (м/с²)", -10, 10, key="a1_input",
    disabled=(st.session_state["mode1"] == "Равномерное")
)
a1 = 0 if st.session_state["mode1"] == "Равномерное" else a1_input

st.sidebar.divider()
st.sidebar.header("🟢 Тело B")

st.sidebar.selectbox(
    "Режим движения B",
    ["Равномерное", "Равноускоренное"],
    key="mode2"
)
x2 = st.sidebar.slider(
    "Начальная координата B (м)", -100, 100, key="x2"
)
v2 = st.sidebar.slider(
    "Начальная скорость B (м/с)", -30, 30, key="v2"
)
a2_input = st.sidebar.slider(
    "Ускорение B (м/с²)", -10, 10, key="a2_input",
    disabled=(st.session_state["mode2"] == "Равномерное")
)
a2 = 0 if st.session_state["mode2"] == "Равномерное" else a2_input

st.sidebar.divider()
t_max = st.sidebar.slider("Время моделирования (с)", 1, 30, 10)
st.sidebar.caption("Все значения указаны в единицах СИ.")

# ---------------------- ФИЗИЧЕСКИЕ РАСЧЁТЫ ----------------------

t = np.linspace(0, t_max, 401)

# Координаты: x = x0 + v0*t + a*t^2/2
s1 = x1 + v1 * t + 0.5 * a1 * t**2
s2 = x2 + v2 * t + 0.5 * a2 * t**2

# Скорости: v = v0 + a*t
speed1 = v1 + a1 * t
speed2 = v2 + a2 * t

acceleration1 = np.full_like(t, a1)
acceleration2 = np.full_like(t, a2)

displacement1 = s1[-1] - x1
displacement2 = s2[-1] - x2

# Путь — сумма модулей малых перемещений.
path1 = float(np.sum((np.abs(speed1[:-1]) + np.abs(speed1[1:])) / 2 * np.diff(t)))
path2 = float(np.sum((np.abs(speed2[:-1]) + np.abs(speed2[1:])) / 2 * np.diff(t)))
average_speed1 = path1 / t_max
average_speed2 = path2 / t_max

# ---------------------- ПОИСК ВСТРЕЧИ ----------------------

A = 0.5 * (a1 - a2)
B = v1 - v2
C = x1 - x2
meeting_time = None
epsilon = 1e-10

if abs(A) < epsilon:
    if abs(B) < epsilon:
        if abs(C) < epsilon:
            meeting_time = 0.0
    else:
        candidate = -C / B
        if -epsilon <= candidate <= t_max + epsilon:
            meeting_time = max(0.0, candidate)
else:
    discriminant = B**2 - 4 * A * C
    if discriminant >= 0:
        roots = [
            (-B - np.sqrt(discriminant)) / (2 * A),
            (-B + np.sqrt(discriminant)) / (2 * A)
        ]
        valid_roots = [
            r for r in roots if -epsilon <= r <= t_max + epsilon
        ]
        if valid_roots:
            meeting_time = max(0.0, min(valid_roots))

meeting_coordinate = None
if meeting_time is not None:
    meeting_coordinate = x1 + v1 * meeting_time + 0.5 * a1 * meeting_time**2

# ---------------------------- ВКЛАДКИ ----------------------------

tab_sim, tab_theory, tab_practice = st.tabs([
    "🚀 Симулятор",
    "📚 Теория",
    "🧠 Практика"
])

# =========================================================
# ВКЛАДКА 1. СИМУЛЯТОР
# =========================================================

with tab_sim:
    st.header("📊 Результаты моделирования")

    c1, c2, c3 = st.columns(3)
    c1.metric("Перемещение A", f"{displacement1:.1f} м")
    c2.metric("Перемещение B", f"{displacement2:.1f} м")
    c3.metric("Время эксперимента", f"{t_max} с")

    c1, c2 = st.columns(2)
    c1.metric("Конечная скорость A", f"{speed1[-1]:.1f} м/с")
    c2.metric("Конечная скорость B", f"{speed2[-1]:.1f} м/с")

    st.subheader("Режимы движения")
    c1, c2 = st.columns(2)
    c1.info(
        f"🔵 **Тело A: {st.session_state['mode1']}**\n\n"
        f"Начальная координата: {x1} м\n\n"
        f"Начальная скорость: {v1} м/с\n\n"
        f"Ускорение: {a1} м/с²"
    )
    c2.success(
        f"🟢 **Тело B: {st.session_state['mode2']}**\n\n"
        f"Начальная координата: {x2} м\n\n"
        f"Начальная скорость: {v2} м/с\n\n"
        f"Ускорение: {a2} м/с²"
    )

    if meeting_time is not None:
        st.success(
            f"🤝 Тела встретятся через **{meeting_time:.2f} с**. "
            f"Координата встречи: **{meeting_coordinate:.2f} м**."
        )
    else:
        st.info("В заданный промежуток времени тела не встретятся.")

    # Таблица текущих параметров
    st.divider()
    st.subheader("📋 Сравнение тел")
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
        "Характеристика": ["Координата (м)", "Скорость (м/с)", "Ускорение (м/с²)"],
        "Тело A": [round(coordinate1, 2), round(current_speed1, 2), a1],
        "Тело B": [round(coordinate2, 2), round(current_speed2, 2), a2]
    })
    st.dataframe(results, use_container_width=True, hide_index=True)

    # Дополнительные показатели
    st.subheader("📐 Путь и средняя скорость")
    p1, p2 = st.columns(2)
    p1.metric("Путь тела A", f"{path1:.2f} м")
    p2.metric("Путь тела B", f"{path2:.2f} м")
    p1.metric("Средняя скорость A", f"{average_speed1:.2f} м/с")
    p2.metric("Средняя скорость B", f"{average_speed2:.2f} м/с")
    st.caption(
        "Путь показывает длину траектории движения, а перемещение — "
        "изменение координаты с учётом направления."
    )

    # ------------------------- АНИМАЦИЯ -------------------------

    st.divider()
    st.subheader("🎬 Анимация движения двух тел")

    meeting_value = meeting_time if meeting_time is not None else -1.0

    animation_html = r"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <style>
      body { font-family: Arial, sans-serif; margin: 0; color: #333; }
      canvas { width: 100%; max-width: 900px; background: #f7f9fc;
               border: 1px solid #e3e8f0; border-radius: 12px; }
      button { padding: 10px 18px; margin: 10px 5px 0 0; border: 0;
               border-radius: 8px; background: #2878df; color: white;
               cursor: pointer; font-size: 14px; }
      button:hover { background: #1d64bd; }
      #info { font-weight: 600; margin-top: 12px; font-size: 14px; }
    </style>
    </head>
    <body>
    <canvas id="graph" width="900" height="460"></canvas><br>
    <button onclick="startAnimation()">▶ Запустить</button>
    <button onclick="pauseAnimation()">Ⅱ Пауза</button>
    <button onclick="resetAnimation()">↻ Сначала</button>
    <div id="info">Время: 0.0 с</div>

    <script>
    (function() {
      const x1 = __X1__, v1 = __V1__, a1 = __A1__;
      const x2 = __X2__, v2 = __V2__, a2 = __A2__;
      const duration = __DURATION__, meetingTime = __MEETING__;

      const canvas = document.getElementById("graph");
      const ctx = canvas.getContext("2d");
      const info = document.getElementById("info");

      const L = 85, R = 35, T = 35, B = 65;
      const W = canvas.width - L - R, H = canvas.height - T - B;

      const end1 = x1 + v1 * duration + 0.5 * a1 * duration * duration;
      const end2 = x2 + v2 * duration + 0.5 * a2 * duration * duration;
      const rawMin = Math.min(x1, x2, end1, end2);
      const rawMax = Math.max(x1, x2, end1, end2);
      const margin = Math.max((rawMax - rawMin) * 0.12, 10);

      // Деления координат — кратные 10 м.
      const minS = Math.floor((rawMin - margin) / 10) * 10;
      const maxS = Math.ceil((rawMax + margin) / 10) * 10;
      const rangeS = Math.max(maxS - minS, 10);
      const roughStep = rangeS / 8;
      const coordinateStep = Math.max(10, Math.ceil(roughStep / 10) * 10);

      let time = 0, running = false, last = null, frameId = null;

      function X(t) { return L + (t / duration) * W; }
      function Y(s) { return T + H - ((s - minS) / rangeS) * H; }

      function drawCurve(v, a, start, color) {
        ctx.strokeStyle = color;
        ctx.lineWidth = 3;
        ctx.beginPath();
        for (let i = 0; i <= 180; i++) {
          const tt = duration * i / 180;
          const s = start + v * tt + 0.5 * a * tt * tt;
          if (i === 0) ctx.moveTo(X(tt), Y(s));
          else ctx.lineTo(X(tt), Y(s));
        }
        ctx.stroke();
      }

      function draw() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);

        // Вертикальная сетка времени
        ctx.strokeStyle = "#e3e8f0";
        ctx.lineWidth = 1;
        ctx.font = "12px Arial";
        ctx.fillStyle = "#555";

        for (let i = 0; i <= 5; i++) {
          const gx = L + W * i / 5;
          ctx.beginPath();
          ctx.moveTo(gx, T);
          ctx.lineTo(gx, T + H);
          ctx.stroke();
          ctx.fillText((duration * i / 5).toFixed(0), gx - 4, T + H + 22);
        }

        // Горизонтальная сетка по координатам
        for (let value = minS; value <= maxS + 0.001; value += coordinateStep) {
          const gy = Y(value);
          ctx.beginPath();
          ctx.moveTo(L, gy);
          ctx.lineTo(L + W, gy);
          ctx.stroke();
          ctx.fillText(value.toFixed(0), 35, gy + 4);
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

        drawCurve(v1, a1, x1, "#2878df");
        drawCurve(v2, a2, x2, "#16a36a");

        if (meetingTime >= 0 && meetingTime <= duration) {
          const mt = x1 + v1 * meetingTime + 0.5 * a1 * meetingTime * meetingTime;
          ctx.strokeStyle = "#e5a000";
          ctx.setLineDash([6, 5]);
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.moveTo(X(meetingTime), T);
          ctx.lineTo(X(meetingTime), T + H);
          ctx.stroke();
          ctx.setLineDash([]);
          ctx.fillStyle = "#a66b00";
          ctx.fillText("Встреча", Math.min(X(meetingTime) + 5, 820), T + 15);
          ctx.beginPath();
          ctx.arc(X(meetingTime), Y(mt), 7, 0, Math.PI * 2);
          ctx.fill();
        }

        const pos1 = x1 + v1 * time + 0.5 * a1 * time * time;
        const pos2 = x2 + v2 * time + 0.5 * a2 * time * time;

        ctx.fillStyle = "#2878df";
        ctx.beginPath(); ctx.arc(X(time), Y(pos1), 9, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = "#16a36a";
        ctx.beginPath(); ctx.arc(X(time), Y(pos2), 9, 0, Math.PI * 2); ctx.fill();

        info.textContent = "Время: " + time.toFixed(1) +
          " с | Координата A: " + pos1.toFixed(1) +
          " м | Координата B: " + pos2.toFixed(1) + " м";
      }

      function animate(timestamp) {
        if (!running) return;
        if (last !== null) time += (timestamp - last) / 1000;
        last = timestamp;
        time = Math.min(time, duration);
        draw();
        if (time < duration) frameId = requestAnimationFrame(animate);
        else running = false;
      }

      window.startAnimation = function() {
        if (time >= duration) window.resetAnimation();
        if (running) return;
        running = true; last = null;
        frameId = requestAnimationFrame(animate);
      };
      window.pauseAnimation = function() {
        running = false;
        if (frameId !== null) cancelAnimationFrame(frameId);
      };
      window.resetAnimation = function() {
        running = false;
        if (frameId !== null) cancelAnimationFrame(frameId);
        time = 0; last = null; draw();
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
    components.html(animation_html, height=550, scrolling=False)

    # ---------------------------- ГРАФИКИ ----------------------------

    st.divider()
    st.subheader("📈 Графики физических характеристик")

    fig, ax = plt.subplots(1, 3, figsize=(17, 4))
    fig.patch.set_alpha(0)

    ax[0].plot(t, speed1, label="Тело A", linewidth=2.5, color="#2878df")
    ax[0].plot(t, speed2, label="Тело B", linewidth=2.5, color="#16a36a")
    ax[0].set_title("Скорость от времени")
    ax[0].set_xlabel("Время (с)")
    ax[0].set_ylabel("Скорость (м/с)")
    ax[0].legend()
    ax[0].grid(alpha=0.3)

    ax[1].plot(t, s1, label="Тело A", linewidth=2.5, color="#2878df")
    ax[1].plot(t, s2, label="Тело B", linewidth=2.5, color="#16a36a")
    ax[1].set_title("Координата от времени")
    ax[1].set_xlabel("Время (с)")
    ax[1].set_ylabel("Координата (м)")
    ax[1].yaxis.set_major_locator(MultipleLocator(5))
    if meeting_time is not None:
        ax[1].scatter(
            [meeting_time], [meeting_coordinate],
            color="orange", s=70, zorder=5, label="Встреча"
        )
    ax[1].legend()
    ax[1].grid(alpha=0.3)

    ax[2].plot(t, acceleration1, label="Тело A", linewidth=2.5, color="#2878df")
    ax[2].plot(t, acceleration2, label="Тело B", linewidth=2.5, color="#16a36a")
    ax[2].set_title("Ускорение от времени")
    ax[2].set_xlabel("Время (с)")
    ax[2].set_ylabel("Ускорение (м/с²)")
    ax[2].legend()
    ax[2].grid(alpha=0.3)

    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    # Скачать таблицу данных
    st.subheader("💾 Данные эксперимента")
    export_data = pd.DataFrame({
        "Время, с": t,
        "Координата A, м": s1,
        "Координата B, м": s2,
        "Скорость A, м/с": speed1,
        "Скорость B, м/с": speed2,
        "Ускорение A, м/с²": acceleration1,
        "Ускорение B, м/с²": acceleration2
    })
    csv_data = export_data.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        "⬇️ Скачать таблицу эксперимента (CSV)",
        data=csv_data,
        file_name="physics_experiment.csv",
        mime="text/csv"
    )

# =========================================================
# ВКЛАДКА 2. ТЕОРИЯ
# =========================================================

with tab_theory:
    st.header("📚 Теоретические сведения")

    st.subheader("1. Равномерное движение")
    st.write(
        "Равномерное движение — это движение, при котором тело "
        "за равные промежутки времени проходит одинаковые пути."
    )
    st.latex(r"x = x_0 + vt")
    st.latex(r"v = \mathrm{const}")
    st.latex(r"a = 0")

    st.subheader("2. Равноускоренное движение")
    st.write(
        "Равноускоренное движение — это движение, при котором "
        "скорость тела за равные промежутки времени изменяется одинаково."
    )
    st.latex(r"x = x_0 + v_0t + \frac{at^2}{2}")
    st.latex(r"v = v_0 + at")
    st.latex(r"a = \mathrm{const}")

    st.subheader("3. Путь и перемещение")
    st.write(
        "Путь — длина траектории, пройденной телом. Перемещение — "
        "изменение координаты тела. Путь не бывает отрицательным, "
        "а перемещение может быть положительным, отрицательным или нулевым."
    )

    st.subheader("4. Отрицательная скорость и ускорение")
    st.write(
        "Скорость и ускорение могут иметь положительные и отрицательные "
        "значения. Знак показывает направление относительно выбранной оси."
    )
    st.info(
        "Если скорость и ускорение имеют одинаковые знаки, модуль скорости "
        "увеличивается. Если знаки разные — модуль скорости уменьшается."
    )

    st.subheader("5. Основные физические величины")
    theory_table = pd.DataFrame({
        "Величина": ["Координата", "Начальная координата", "Скорость", "Ускорение", "Время"],
        "Обозначение": ["x", "x₀", "v", "a", "t"],
        "Единица измерения": ["метр (м)", "метр (м)", "м/с", "м/с²", "секунда (с)"]
    })
    st.dataframe(theory_table, use_container_width=True, hide_index=True)

    st.subheader("6. Как пользоваться симулятором")
    st.write("""
    1. Выбери готовый сценарий или задай собственные параметры.
    2. Настрой координаты, скорости и ускорения тел.
    3. Установи время моделирования.
    4. Запусти анимацию и изучи графики.
    5. Выбери момент времени, чтобы сравнить характеристики тел.
    6. При необходимости скачай таблицу результатов.
    """)

# =========================================================
# ВКЛАДКА 3. ПРАКТИКА
# =========================================================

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
            "options": ["10 м/с²", "0 м/с²", "1 м/с²"],
            "answer": "0 м/с²"
        },
        {
            "question": "3. Какая формула описывает скорость при равноускоренном движении?",
            "options": ["v = v₀ + at", "v = s / t²", "v = at²"],
            "answer": "v = v₀ + at"
        },
        {
            "question": "4. В каких единицах измеряется ускорение?",
            "options": ["м/с", "метр", "м/с²"],
            "answer": "м/с²"
        },
        {
            "question": "5. Как выглядит график ускорения при постоянном ускорении?",
            "options": ["Горизонтальная прямая", "Парабола", "Окружность"],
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
        score = sum(
            answers[i] == question["answer"]
            for i, question in enumerate(questions)
        )
        st.subheader("Результат теста")
        st.metric("Правильных ответов", f"{score} из {len(questions)}")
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

# ---------------------------- ПОДВАЛ ----------------------------

st.divider()
st.caption(
    "Physics Simulator 3.0 | Учебный проект по физике и информатике"
)
