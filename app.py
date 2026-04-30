import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from text import Text  # Импортируем твой класс

st.set_page_config(page_title="Text Analyzer Pro", layout="wide")

st.title("📊 Text Intelligence Dashboard")
st.subheader("Глубокий анализ синтаксиса и структуры текста")

# 1. Ввод данных
input_method = st.radio("Выберите способ ввода:", ("Вставить текст", "Загрузить .txt файл"))

user_text = ""
if input_method == "Вставить текст":
    user_text = st.text_area("Введите ваш текст здесь:", height=200)
else:
    uploaded_file = st.file_uploader("Выберите файл", type="txt")
    if uploaded_file:
        user_text = uploaded_file.read().decode("utf-8")

if user_text:
    # Сохраняем временный файл, так как твой класс пока требует filename
    with open("temp_analysis.txt", "w", encoding="utf-8") as f:
        f.write(user_text)

    # Инициализируем твой класс
    analyzer = Text("temp_analysis.txt")

    # 2. Метрики (в ряд)
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Всего предложений", analyzer.sentences_count())
    col2.metric("Смайликов", analyzer.smiles_count())

    mean_sent, mean_word = analyzer.mean_sentence_and_word_length()
    col3.metric("Ср. длина предложения", f"{mean_sent} симв.")
    col4.metric("Ср. длина слова", f"{mean_word} симв.")

    # 3. Визуализация типов предложений
    st.write("---")
    st.subheader("Распределение типов предложений")

    data = {
        "Тип": ["Повествовательные", "Вопросительные", "Побудительные"],
        "Кол-во": [
            analyzer.narrative_sentences_count(),
            analyzer.interrogative_sentences_count(),
            analyzer.incentive_sentences_count()
        ]
    }
    df_types = pd.DataFrame(data)
    st.bar_chart(df_types.set_index("Тип"))

    # 4. Дополнительные фишки
    with st.expander("Посмотреть найденные слова с интервалом g-o"):
        st.write(", ".join(analyzer.word_g_o_interval()))

    # 5. Экспорт результатов
    st.write("---")
    if st.button("Сгенерировать ZIP-отчет"):
        # Твой метод уже создает архив new_archive.zip
        with open("new_archive.zip", "rb") as fp:
            st.download_button(
                label="Скачать архив с результатами",
                data=fp,
                file_name="analysis_results.zip",
                mime="application/zip"
            )