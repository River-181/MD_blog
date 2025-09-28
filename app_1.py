import streamlit as st
import numpy as np
import pandas as pd
import platform
import plotly.express as px
import plotly

# 페이지 설정

# 사이드바 - 메타데이터 심기
with st.sidebar:
    st.header("과목 및 과제 정보")
    school = st.text_input("학교", value="충남대학교")
    subject = st.text_input("과목", value="기계학습과 딥러닝")
    professor = st.text_input("교수자", value="문현수")
    course = st.text_input("과목/주차", value="ML·DL 2주차")
    date = st.text_input("제출일", value="2025.09.12")
    edit_date = st.text_input("수정일", value=" ")  # 일단 비워둠 추후 수정일 넣을 수도 있으니까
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
st.title("MD_02 : Streamlit 데이터 분석 시각화")
st.write("심리학과 학생의 기계학습·딥러닝 공부노트 및 과제 노트")
st.write("Streamlit으로 실험·시뮬레이션을 재현하고, 그래프 선택 이유와 심리학적 해석을 함께 기록합니다.")

st.markdown("---")

# 1) 주사위 데이터 ========================
# 막대그래프. 처음에 파이차트 하려다가 바꿨다
st.header("주사위 시뮬레이션")
st.write(
    "- 그래프: 6면체 주사위를 여러 번 던져 각 눈(1~6)의 빈도를 관찰\n"
    "- 특징: 막대그래프로 표본 크기에 따른 변동성과 대수의 법칙을 시각화\n"
    "- 심리학 연결: 심리학적으로 무작위성, 확률 직관, 도박사의 오류 등과 연결해 해석"
)

num_rolls = st.slider("던질 횟수 (num_rolls)", 100, 10000, 1000, step=100)
# np.random.seed() 써야하나 고민했는데, 매번 바뀌는게 재미있어서 안 쓴다
dice = np.random.randint(1, 7, size=num_rolls)
df_dice = pd.DataFrame({"주사위 눈": dice})

# 1~6이 다 안 나올 때가 있어서 그래프가 이상했다
# reindex 쓰는거 구글링해서 찾았다
faces = pd.Index([1, 2, 3, 4, 5, 6], name="주사위 눈")
counts = df_dice["주사위 눈"].value_counts().reindex(faces, fill_value=0)
fig_dice = px.bar(x=counts.index, y=counts.values, labels={"x": "눈", "y": "빈도"}, title="주사위 눈 빈도")
st.plotly_chart(fig_dice, use_container_width=True)

with st.expander("데이터 미리보기"):
    st.dataframe(df_dice.head())
st.caption("작은 표본은 변동이 크고, 표본이 커질수록 비율이 안정화된다.")  # 이거 맞나? 교과서에서 봤는데

st.markdown("---")

# 2) 분포 시각화 ========================
# 히스토그램 3개를 나란히 놓는게 좋을지 세로로 놓는게 좋을지 고민했다
st.header("확률분포")
st.write(
    "- 그래프: 정규분포, 균등분포, 지수분포 등 다양한 연속 확률분포에서 샘플을 추출하고 히스토그램으로 시각화\n"
    "- 특징: 분포별 특성(대칭성, 치우침 등)과 샘플 수에 따른 분포 형태 변화를 관찰\n"
    "- 심리학 연결: 심리 데이터(점수, 반응시간 등) 해석에 분포 이해가 중요"
)

col1, col2 = st.columns([1, 2])
with col1:
    sample_size = st.slider("샘플 수 (sample_size)", 100, 50000, 2000, step=100)

# 분포별 데이터 생성
x_norm = np.random.normal(0, 1, size=sample_size)  # 표준정규분포
x_unit = np.random.uniform(-3, 3, size=sample_size)  # -3~3 균등분포
x_exp = np.random.exponential(1.0, size=sample_size)  # 지수분포 람다=1

# 3개 히스토그램 가로배치 - 이게 레이아웃상 제일 깔끔한 것 같다
col_norm, col_unit, col_exp = st.columns(3)
with col_norm:
    st.subheader("정규분포 (Normal)")
    # nbins=60으로 했는데 너무 세밀한가? 30이 나을까?
    fig_norm = px.histogram(x=x_norm, nbins=60, title=None, labels={"x": "값", "y": "도수"})
    st.plotly_chart(fig_norm, use_container_width=True)
with col_unit:
    st.subheader("균등분포 (Uniform)")
    fig_unit = px.histogram(x=x_unit, nbins=60, title=None, labels={"x": "값", "y": "도수"})
    st.plotly_chart(fig_unit, use_container_width=True)
with col_exp:
    st.subheader("지수분포 (Exponential)")
    fig_exp = px.histogram(x=x_exp, nbins=60, title=None, labels={"x": "값", "y": "도수"})
    st.plotly_chart(fig_exp, use_container_width=True)

with st.expander("데이터 미리보기"):
    st.write("정규분포 샘플:")
    st.dataframe(pd.DataFrame({"값": x_norm}).head())
    st.write("균등분포 샘플:")
    st.dataframe(pd.DataFrame({"값": x_unit}).head())
    st.write("지수분포 샘플:")
    st.dataframe(pd.DataFrame({"값": x_exp}).head())

st.markdown("---")

# 3) 성적 데이터 ========================
st.header("성적 데이터")
st.write(
    "- 그래프: 막대그래프 — 등급별 학생 수, 과목별 등급 평균 비교, 결측치 포함 데이터 처리\n"
    "- 심리학 연결: 집단 분산 구조, 결측치 처리, 조건 필터링 실습"
)

n = st.slider("학생 수 (n)", 100, 2000, 1000, step=100)
rng = np.random.default_rng()  # 이게 최신 방법이라던데 맞나?
df = pd.DataFrame({
    'student_id': np.arange(1, n+1),
    'grade': rng.choice(['A','B','C','D'], size=n, p=[0.2,0.4,0.3,0.1]),  # 확률 적당히 설정
    'math': rng.normal(70, 10, size=n).clip(0,100),  # clip으로 0~100 제한
    'eng': rng.normal(72, 12, size=n).clip(0,100),
    'kor': rng.normal(75, 8, size=n).clip(0,100)
})
# 결측치 만들어본다. 현실 세계에는 빠진 값이 있을 수도 있으니
df.loc[rng.choice(df.index, size=20, replace=False), 'eng'] = np.nan

with st.expander("데이터 미리보기"):
    st.dataframe(df.head())
    st.write(df.describe(include='all'))  # include='all' 안하면 숫자만 나와서 당황했다

# 조건 필터링 부분 - fillna(-1) 이게 맞는 방법인가 싶지만 일단 작동한다
mask = (df['math'] > df['eng'].fillna(-1)) & (df['kor'] >= 80)

# 표 2개 배치
col_tbl1, col_tbl2 = st.columns(2)
with col_tbl1:
    st.subheader("조건 필터링 결과 (수학>영어, 국어≥80)")
    st.dataframe(df[mask].head(10))  # 10개만 보여줌 너무 많으면 화면 어수선하다

# groupby 부분 - 이거 계속 오류나서 reset_index() 붙였는데 왜 필요한지 잘 모르겠다
grouped = df.groupby('grade').agg(
    math_mean=('math','mean'),
    eng_mean=('eng','mean'),  # 결측치는 자동으로 제외되는게 맞나?
    kor_mean=('kor','mean'),
    count=('student_id','count')
).reset_index()

with col_tbl2:
    st.subheader("등급별 과목 평균 및 학생 수")
    st.dataframe(grouped)

# 그래프 2개 배치
col_fig1, col_fig2 = st.columns(2)
with col_fig1:
    grade_count = df['grade'].value_counts().sort_index()
    fig_grade = px.bar(
        x=grade_count.index,
        y=grade_count.values,
        labels={"x": "등급", "y": "학생 수"},
        title="등급별 학생 수 (이산 카테고리)"
    )
    st.plotly_chart(fig_grade, use_container_width=True)
with col_fig2:
    # melt 함수 잘 모르겠다 구글링했다
    fig_grouped = px.bar(
        grouped.melt(id_vars='grade', value_vars=['math_mean','eng_mean','kor_mean'],
                     var_name='과목', value_name='평균점수'),
        x='grade', y='평균점수', color='과목', barmode='group',
        title="등급별 과목 평균 비교"
    )
    st.plotly_chart(fig_grouped, use_container_width=True)

st.markdown("---")

# 4) 시계열 데이터 ========================
st.header("시계열 데이터: 발달과 변화")
st.write(
    "- 그래프: 선그래프 — 시간에 따른 추세와 변동 파악\n"
    "- 심리학 연결: 발달·학습 곡선, 중재 효과의 시간적 경향"
)

num_days = st.slider("시계열 기간(일)", 30, 730, 200, step=10)
start_date = st.date_input("시작일자", pd.to_datetime("2025-09-08").date())

# 시계열 데이터 생성 - cumsum() 이거 써서 누적합 만든다
date_index = pd.date_range(start=start_date, periods=num_days, freq='D')
# 트렌드 + 노이즈 + 누적 - 이게 현실적인 시계열 같나?
ts = pd.DataFrame({
    'date': date_index,
    'value': (np.linspace(0, 10, len(date_index)) + np.random.normal(0, 1, len(date_index))).cumsum()
})
ts = ts.set_index('date')  # 인덱스를 날짜로 해야 resample이 된다

# 리샘플링과 이동평균 - 이 부분 구글링 했다
weekly = ts.resample('W').mean()  # 주간 평균
rolling7 = ts.rolling(window=7, min_periods=1).mean()  # min_periods=1 이거 없으면 처음에 NaN 나온다

# 그래프 2개 배치
col1, col2 = st.columns(2)
with col1:
    st.subheader("일간 시계열 값")
    # reset_index() 안하면 plotly에서 인식 못한다
    fig_daily = px.line(ts.reset_index(), x="date", y="value", title="일간 시계열 값", labels={"date": "날짜", "value": "값"})
    st.plotly_chart(fig_daily, use_container_width=True)
with col2:
    st.subheader("7일 이동평균")
    fig_roll = px.line(rolling7.reset_index(), x="date", y="value", title="7일 이동평균 (시계열)", labels={"date": "날짜", "value": "값"})
    st.plotly_chart(fig_roll, use_container_width=True)

with st.expander("데이터 미리보기"):
    st.write("원본 데이터:")
    st.dataframe(ts.head())
    st.write("주간 평균:")
    st.dataframe(weekly.head())
    st.write("7일 이동평균:")
    st.dataframe(rolling7.head())

st.markdown("---")

# 바닥글
st.caption(
    f"제출자: {student_id} {student_name} · {course} | 그래프 선택 이유와 심리학적 해석을 함께 기록하여 이해를 높임.\n"
    "| AI 도구: GPT-5, GitHub Copilot 활용 | 참고: 충남대학교 기계학습과 딥러닝 2주 차 학습자료, https://docs.streamlit.io/, https://plotly.com/python/, https://psystat.tistory.com/217 "
)