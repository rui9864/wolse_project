import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# 가상 월세 데이터
data = {
    "area": [8, 12, 15, 20, 25, 30, 35, 40, 45, 50],
    "room_count": [1, 1, 2, 2, 2, 3, 3, 3, 4, 4],
    "station_dist": [5, 10, 3, 15, 8, 20, 6, 12, 4, 9],
    "rent": [40, 55, 70, 85, 100, 120, 135, 150, 170, 190]
}
df = pd.DataFrame(data)

X = df[["area", "room_count", "station_dist"]]
y = df["rent"]

model = LinearRegression()
model.fit(X, y)

# 모델 평가 R²
score = model.score(X, y)
print(f"모델 R² 점수: {score:.2f}")

joblib.dump(model, "house_model.joblib")
print("모델 학습 완료, house_model.joblib 저장됨")
