import io                           # 파일 입출력 및 시스템 관련 기능 제공
import sys                          # 파일 입출력 및 시스템 관련 기능 제공
import numpy as np                  # 수치 연산 및 배열 처리 (여기서는 사용되지 않음)
import pandas as pd 
import matplotlib.pyplot as plt
import platform
import plotly.express as px         # 대화형 시각화
import plotly.graph_objects as go
import streamlit as st
import pickle
import sklearn
from sklearn import tree
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import classification_report, f1_score
from matplotlib import font_manager # matplotlib은 한글 폰트 설정에만 사용되고, 실제 시각화는 plotly로 처리됨

# 한글 폰트 설정
plt.rcParams['axes.unicode_minus'] = False
if platform.system() == 'Darwin':  # macOS
    plt.rc('font', family='AppleGothic')
elif platform.system() == 'Windows':
    plt.rc('font', family='Malgun Gothic')
else:  # Linux
    plt.rc('font', family='NanumGothic')

# 페이지 설정
st.set_page_config(page_title="타슈 귀환 예측", page_icon="🚲", layout="wide")

# 사이드바 - 메타데이터
with st.sidebar:
    st.header("과목 및 과제 정보")
    school = st.text_input("학교", value="충남대학교")
    subject = st.text_input("과목", value="기계학습과 딥러닝")
    professor = st.text_input("교수자", value="문현수")
    course = st.text_input("과목/주차", value="ML·DL 4주차")
    date = st.text_input("제출일", value="2025.09.26")
    edit_date = st.text_input("수정일", value=" ")  
    st.markdown("---")
    st.subheader("학생 정보")
    student_id = st.text_input("학번", value="202100739")
    student_name = st.text_input("이름", value="김주용")
    st.markdown("---")
    st.subheader("환경 정보")
    st.write("- Python:", platform.python_version())
    st.write("- OS:", platform.system())
    st.write("- Streamlit:", st.__version__)
    st.write("- Pandas:", pd.__version__)
    st.write("- Sklearn:", sklearn.__version__)
    st.markdown("---")
    st.caption("이 앱은 타슈 대여 데이터를 활용한 결정트리 분석과 귀환 예측을 수행합니다.")

# 메인 타이틀
st.title("MD_04 : 타슈 귀환 여부 예측 서비스")
st.write("심리학과 학생의 기계학습·딥러닝 과제 노트")
st.write("결정트리 모델을 활용하여 타슈 대여 시 같은 정류장으로 귀환할지 예측합니다.")

st.markdown("---")

# 사용법 안내
st.info(
    "💡 **사용법 안내**\n\n"
    "1. 모델이 자동으로 로드됩니다.\n"
    "2. 대여 조건을 입력하여 귀환 여부를 예측해보세요.\n\n"
    "**예측 특성**: 대여시간(0-23), 요일(0-6), 월(1-12), 구"
)

# 사전 학습된 모델 로드
model_path = "tashu_return_model.pkl"

with open(model_path, 'rb') as f:
    model = pickle.load(f)
    if model is None:
        st.error("모델 파일을 불러오는 데 실패했습니다. 'tashu_return_model.pkl' 파일이 올바른지 확인해주세요.")
        st.stop()
    else:
        st.success("모델이 성공적으로 로드되었습니다.")

st.header("타슈 귀환 여부 예측")
st.write("대여 조건을 입력하여 같은 정류장으로 귀환할지 예측해보세요.")

st.write("""
### 개괄
이 모델은 대전시 타슈 공공데이터를 기반으로 학습된 결정 트리(Decision Tree) 모델입니다.

분석 결과, 전체 대여 건 중 원래 장소로 귀환하는 비율은 매우 낮아 클래스 불균형 문제가 있었습니다.
이 문제를 해결하기 위해 class_weight='balanced' 옵션을 적용하여, 귀환하는 경우(소수 클래스)를 더 잘 예측하도록 모델을 보정했습니다.

따라서 모델은 주말과 특정 시간대 등 귀환 확률이 높은 조건에 더 민감하게 반응합니다.\n

### 클래스 불균형
         
분석 결과, 전체 대여 건 중 원래 장소로 귀환하는 비율은 약 15%로 매우 낮아 클래스 불균형 문제가 있었습니다:\n
- 편도 이용: 약 754,188건 (85%)\n
- 귀환 이용: 약 133,092건 (15%)\n
이 문제를 해결하기 위해 class_weight='balanced' 옵션을 적용하여, 귀환하는 경우(소수 클래스)를 더 잘 예측하도록 모델을 보정했습니다.

### [불균형 해결 모델] 성능 지표:\n
- 학습 정확도: 0.6298 \n
- 테스트 정확도: 0.6307 \n
- F1 점수: 0.2127 (귀환 클래스 기준)\n

특징: 주말과 특정 시간대 등 귀환 확률이 높은 조건에 더 민감하게 반응
    
         
""")

# 입력 위젯들
hour = st.number_input("대여 시간 (0~23)", min_value=0, max_value=23, value=12)
day_options = ['월요일', '화요일', '수요일', '목요일', '금요일', '토요일', '일요일']
day_str = st.selectbox("대여 요일", day_options)
month = st.selectbox("대여 월", list(range(1, 13)), index=8)

# 노트북에서 확인된 구 목록 (유상구를 유성구로 통합)
gu_options = ['대덕구', '동구', '서구', '유성구', '중구']
gu = st.selectbox("대여 구", gu_options)

# 요일 매핑 (노트북과 동일: 0=월요일, 6=일요일)
day_map = {'월요일': 0, '화요일': 1, '수요일': 2, '목요일': 3, '금요일': 4, '토요일': 5, '일요일': 6}

# 예측 버튼
if st.button('귀환 여부 예측', type="primary"):
    try:
        # 노트북의 특성 생성 방식을 정확히 재현
        df_feature = pd.DataFrame({
            '대여시': [hour],
            '대여요일': [day_map[day_str]],
            '대여월': [month], 
            '대여_구': [gu]
        })
        
        # 노트북과 동일한 방식으로 원핫인코딩 적용
        features = ['대여시', '대여요일', '대여_구', '대여월']
        categorical_features = ['대여요일', '대여_구', '대여월']
        
        X_input = pd.get_dummies(df_feature[features], columns=categorical_features)
        
        # 모델이 학습할 때 사용한 모든 컬럼을 포함하도록 조정
        # 누락된 컬럼들을 0으로 채움
        expected_columns = [
            '대여시', '대여요일_0', '대여요일_1', '대여요일_2', '대여요일_3', 
            '대여요일_4', '대여요일_5', '대여요일_6', '대여_구_대덕구', '대여_구_동구', 
            '대여_구_서구', '대여_구_유성구', '대여_구_중구', '대여월_1', '대여월_2', 
            '대여월_3', '대여월_4', '대여월_5', '대여월_6', '대여월_7', '대여월_8', 
            '대여월_9', '대여월_10', '대여월_11', '대여월_12'
        ]
        
        # 누락된 컬럼을 0으로 추가
        for col in expected_columns:
            if col not in X_input.columns:
                X_input[col] = 0
                
        # 컬럼 순서를 맞춤
        X_input = X_input[expected_columns]
        
        # 예측 실행
        prediction = model.predict(X_input)[0]
        probability = model.predict_proba(X_input)[0] if hasattr(model, 'predict_proba') else None
        
        # 디버깅 정보 표시
        st.write("**디버깅 정보**")
        st.write(f"- 입력 데이터 형태: {X_input.shape}")
        st.write(f"- 원시 예측값: {prediction}")
        
        # 결과 표시
        st.markdown("---")
        st.subheader("예측 결과")
        
        if prediction == 1:
            st.success("🔄 **귀환 예상**")
            st.write("같은 정류장으로 돌아올 가능성이 높습니다!")
        else:
            st.info("➡️ **편도 이용 예상**")
            st.write("다른 정류장에서 반납할 가능성이 높습니다.")
        
        # 분류 확률 제공
        if probability is not None:
            st.write("**예측 확률**")
            st.write(f"- 편도 (클래스 0): {probability[0]:.1%}")
            st.write(f"- 귀환 (클래스 1): {probability[1]:.1%}")

    except Exception as e:
        st.error(f"예측 중 오류가 발생했습니다: {e}")
        st.info("모델 파일이 올바른지 확인해주세요.")
        import traceback
        st.text(traceback.format_exc())

# 바닥글
st.caption(
    f"제출자: {student_id} {student_name} · {course} | .\n"
    "| AI 도구: GPT-5, GitHub Copilot 활용 | 참고: 충남대학교 기계학습과 딥러닝 4주 차 학습자료, https://docs.streamlit.io/, https://plotly.com/python/, https://psystat.tistory.com/217, https://scikit-learn.org "
)