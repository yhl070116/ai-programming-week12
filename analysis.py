import pandas as pd


def 정제(df):
    # 원본을 변경하지 않도록 복사본을 만든다.
    결과 = df.copy()

    # 1단계: 점수가 결측값이거나 공백뿐인 행을 삭제한다.
    점수문자열 = 결과["점수"].astype("string").str.strip()
    결과 = 결과.loc[점수문자열.notna() & (점수문자열 != "")].copy()
    print("1단계 후 남은 행 수:", len(결과))

    # 2단계: 모든 열이 같은 행은 첫 번째 행만 남긴다.
    결과 = 결과.drop_duplicates().copy()
    print("2단계 후 남은 행 수:", len(결과))

    # 3단계: 반과 과목의 앞뒤 공백을 제거한다.
    결과["반"] = 결과["반"].str.strip()
    결과["과목"] = 결과["과목"].str.strip()
    print("3단계 후 남은 행 수:", len(결과))

    # 4단계: 점수가 0 이상 100 이하의 정수인 행만 남긴다.
    점수 = pd.to_numeric(결과["점수"], errors="coerce")
    유효한점수 = 점수.between(0, 100) & (점수 % 1 == 0)
    결과 = 결과.loc[유효한점수].copy()
    결과["점수"] = 점수.loc[유효한점수].astype(int)
    print("4단계 후 남은 행 수:", len(결과))

    return 결과