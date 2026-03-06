import json
import streamlit as st
from convert import clean_line, convert_section

st.set_page_config(page_title="JSON Refactor", page_icon="🔧")
st.title("JSON Format Converter")
st.caption("source.json 형식 → format.json 형식 변환기")

col_file, col_name = st.columns([3, 1])
with col_file:
    uploaded = st.file_uploader("JSON 파일을 업로드하세요", type=["json"])
with col_name:
    file_prefix = st.text_input("파일명 (n-n)", value="1-1", placeholder="1-2")

if uploaded is not None:
    try:
        data = json.loads(uploaded.read().decode("utf-8"))
    except json.JSONDecodeError:
        st.error("올바른 JSON 파일이 아닙니다.")
        st.stop()

    sections = [s for s in data if s.get("type") == "section"]
    st.info(f"총 **{len(sections)}개** 섹션이 감지되었습니다. 각 섹션의 startTime을 입력하세요.")

    st.divider()

    times = []
    for i, section in enumerate(sections):
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"**{section.get('title', f'섹션 {i+1}')}**")
        with col2:
            t = st.text_input(
                "mm:ss",
                value="00:00",
                key=f"time_{i}",
                label_visibility="collapsed",
                placeholder="mm:ss",
            )
            times.append(t)

    st.divider()

    if st.button("변환하기", type="primary", use_container_width=True):
        # mm:ss → 초 변환
        parsed_times = []
        for i, t in enumerate(times):
            parts = t.strip().split(":")
            if len(parts) != 2 or not parts[0].isdigit() or not parts[1].isdigit():
                st.error(f"섹션 {i+1}의 시간 형식이 올바르지 않습니다: `{t}` (mm:ss 형식으로 입력)")
                st.stop()
            minutes, seconds = int(parts[0]), int(parts[1])
            parsed_times.append(float(minutes * 60 + seconds))

        # 변환 실행
        result = [
            convert_section(section, start_time=pt)
            for section, pt in zip(sections, parsed_times)
        ]

        result_json = json.dumps(result, ensure_ascii=False, indent=2)

        st.subheader("변환 결과")
        st.json(result)

        st.download_button(
            label="JSON 파일 다운로드",
            data=result_json,
            file_name=f"{file_prefix}.json",
            mime="application/json",
            use_container_width=True,
        )
