import io                           # 파일 입출력 및 시스템 관련 기능 제공
import sys                          # 파일 입출력 및 시스템 관련 기능 제공
import numpy as np                  # 수치 연산 및 배열 처리 (여기서는 사용되지 않음)
import pandas as pd 
import matplotlib.pyplot as plt
import platform
import plotly.express as px         # 대화형 시각화
import plotly
import streamlit as st
from matplotlib import font_manager # matplotlib은 한글 폰트 설정에만 사용되고, 실제 시각화는 plotly로 처리됨


# 나눔고딕 한글 설정
plt.rcParams['axes.unicode_minus'] = False
try:
    installed_fonts = {f.name for f in font_manager.fontManager.ttflist}
    if 'NanumGothic' in installed_fonts:
        plt.rc('font', family='NanumGothic')
    # 나눔고딕 없으면 그냥 넘어간다. 어차피 plotly 쓸거라 상관없음
except Exception:
    pass

# 페이지 설정

# 사이드바 - 메타데이터 심기
with st.sidebar:
    st.header("과목 및 과제 정보")
    school = st.text_input("학교", value="충남대학교")
    subject = st.text_input("과목", value="기계학습과 딥러닝")
    professor = st.text_input("교수자", value="문현수")
    course = st.text_input("과목/주차", value="ML·DL 3주차")
    date = st.text_input("제출일", value="2025.09.19")
    edit_date = st.text_input("수정일", value=" ")  
    st.markdown("---")
    st.subheader("학생 정보")
    student_id = st.text_input("학번", value="202100739")
    student_name = st.text_input("이름", value="김주용")
    st.markdown("---")
    st.subheader("환경 정보")
    # 과거의 나를 칭찬한다
    st.write("- Python:", platform.python_version())
    st.write("- OS:", platform.system())
    st.write("- Streamlit:", st.__version__)
    st.write("- Plotly:", plotly.__version__)
    st.write("- Pandas:", pd.__version__)
    st.markdown("---")
    st.caption("이 앱은 '과제 결과물'이자 학습한 실습 내용을 정리하고, 시각화를 통해 이해를 심화하는 일종의 '노트'입니다.")


# 메인 타이틀
st.title("MD_03 : 타슈 탐색적 데이터 분석")
st.write("심리학과 학생의 기계학습·딥러닝 공부노트 및 과제 노트")
st.write("Streamlit으로 타슈 대여정보 파일을 업로드하고, 탐색적 데이터 분석(EDA)을 수행합니다.")


st.markdown("---")
st.header("타슈 데이터 업로드 및 탐색적 분석 (EDA)")
st.write(
    "- 사용자가 타슈 데이터를 업로드하면 주요 통계와 다양한 시각화를 제공합니다.\n"
    "- 연도, 월, 요일, 시간, 구, 동별 대여량을 한눈에 확인할 수 있습니다.\n"
    "- 데이터는 CSV 파일(여러 개 가능)로 업로드하세요. (예: 대여일시, 반납일시, 대여_구, 대여_동 등 포함)"
)


# 0) 파일 업로드 및 로드 ========================

uploaded_files = st.file_uploader(
    "타슈 데이터 CSV 업로드 (여러 개 가능)", 
    type=["csv"], 
    accept_multiple_files=True,
    help='예: 타슈sample/ 디렉터리의 여러 CSV를 모두 선택해서 업로드'
)

@st.cache_data(show_spinner=False)
def load_concat_csv(files) -> pd.DataFrame:
    if not files:
        return pd.DataFrame()
    dfs = []
    for file in files:
        try:
            df = pd.read_csv(file, encoding="utf-8")        # 일단 utf-8로 시도
        except UnicodeDecodeError:
            file.seek(0)
            df = pd.read_csv(file, encoding="euc-kr")       # 안 되면 euc-kr로 시도
        dfs.append(df)
    out = pd.concat(dfs, ignore_index=True)                 # concat으로 여러 파일 합치기
    return out

# 파일이 없으면 여기서 멈춤
if not uploaded_files:
    st.info("왼쪽/위의 업로드 위젯에 CSV들을 올리면 자동으로 분석이 시작됩니다.")
    st.stop()

df = load_concat_csv(uploaded_files)
if df.empty:
    st.warning("업로드된 파일에서 데이터를 읽지 못했습니다. CSV 형식을 확인해주세요.")
    st.stop()



# 1) 타슈 데이터 업로드 및 탐색적 분석 ========================

## 1-1) 기본 정보
required_cols = [                                            # 필수 컬럼명 확인
    '대여일시','반납일시','대여_구','대여_동','반납_구','반납_동',
    '대여_대여소명','반납_대여소명','이용시간(분)','이용거리(km)'
]
missing = [c for c in required_cols if c not in df.columns]
if missing:
    st.error(f"필수 컬럼이 없습니다: {missing}")
    st.stop()

st.success(f"총 {len(df):,}건 로드 완료, 컬럼 수 {df.shape[1]}개")


## 1-2) 데이터프레임 출력
with st.expander("데이터 미리보기 (상위 5행)"):
    st.dataframe(df.head())
    st.write(df.columns)        # 컬럼명 확인용


## 1-3) 날짜 파싱 및 기본 통계 - 핵심 부분
rent_df = pd.to_datetime(df['대여일시'], errors='coerce')     # coerce 옵션으로 파싱 실패시 NaT
ret_df = pd.to_datetime(df['반납일시'], errors='coerce')    

st.info(f"대여일시: {rent_df.min()} ~ {rent_df.max()} | 반납일시: {ret_df.min()} ~ {ret_df.max()}")


## 1-4) 시각화 (Plotly)


### 1-4-1) 연도별 대여량 - 막대그래프가 적절
yearly = rent_df.dt.year.value_counts().sort_index()
fig_year = px.bar(x=yearly.index.astype(str), y=yearly.values,
                  labels={"x": "연도", "y": "건수"}, title="연도별 대여 건수")
st.plotly_chart(fig_year, use_container_width=True)

### 1-4-2) 월별 대여량 - 시간 흐름이므로 선 그래프가 적절
monthly = rent_df.dt.to_period('M').value_counts().sort_index()
fig_month = px.line(x=monthly.index.astype(str), y=monthly.values, markers=True,
                    labels={"x": "월", "y": "건수"}, title="월간 대여 건수")
st.plotly_chart(fig_month, use_container_width=True)

### 1-4-3) 요일별 대여량
weekday_name = rent_df.dt.day_name()
order_en = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
weekday_map = {'Sunday': '일요일', 'Monday': '월요일', 'Tuesday': '화요일', 
               'Wednesday': '수요일', 'Thursday': '목요일', 'Friday': '금요일', 'Saturday': '토요일'}
cnt_by_wd = weekday_name.value_counts().reindex(order_en)   # 월요일부터 순서대로
fig_wd = px.bar(x=[weekday_map[d] for d in cnt_by_wd.index], y=cnt_by_wd.values,
                labels={"x": "요일", "y": "건수"}, title="요일별 대여 건수")
st.plotly_chart(fig_wd, use_container_width=True)

### 1-4-4) 시간대별 대여량
hour = rent_df.dt.hour
cnt_by_hour = hour.value_counts().sort_index()
fig_hour = px.line(x=cnt_by_hour.index, y=cnt_by_hour.values, markers=True,
                   labels={"x": "시간(시)", "y": "건수"}, title="시간대별 대여 건수")
st.plotly_chart(fig_hour, use_container_width=True)

### 1-4-5) 구별 대여량
cnt_by_gu = df['대여_구'].value_counts()
fig_gu = px.bar(x=cnt_by_gu.index, y=cnt_by_gu.values,
                labels={"x": "구", "y": "건수"}, title="구별 대여 건수")
st.plotly_chart(fig_gu, use_container_width=True)

### 1-4-6) 동별 대여량 (상위 20개)
cnt_by_dong = df['대여_동'].value_counts().head(20)
fig_dong = px.bar(x=cnt_by_dong.index, y=cnt_by_dong.values,
                  labels={"x": "동", "y": "건수"}, title="동별 대여 건수 (Top 20)")
st.plotly_chart(fig_dong, use_container_width=True)

st.caption("※ 업로드한 데이터의 주요 통계와 시각화를 자동으로 제공합니다. 컬럼명이 다를 경우 오류가 발생할 수 있습니다.")


# 바닥글
st.caption(
    f"제출자: {student_id} {student_name} · {course} | 그래프 선택 이유와 심리학적 해석을 함께 기록하여 이해를 높임.\n"
    "| AI 도구: GPT-5, GitHub Copilot 활용 | 참고: 충남대학교 기계학습과 딥러닝 3주 차 학습자료, https://docs.streamlit.io/, https://plotly.com/python/, https://psystat.tistory.com/217 "
)