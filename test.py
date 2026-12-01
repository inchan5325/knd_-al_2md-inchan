# print("=" * 50)
# print("비전AI 스마트 안전관제 시스템")
# print("=" * 50)
# print("=" * 30)
# print(" - 시스템 버전: v1.0")
# print(" - 시작 시간 : 2026-04-30 09:00:00")
# print(" - 연결된 카메라: 4대")
# print(" - 등록 작업자: 12명")
# print()
# print("시스템 가동 중...")


# worker_id = "w2026045"
# worker_name = "김안전"
# worker_age = 35
# risk_score = 25
# is_avtive = True
# print(worker_id, worker_name, sep=" | ")
# risk_score = 80
# print("점수:", risk_score)

# # four_types.py

# worker_count = 12
# average_score = 72.5
# warker_name = "김안전"
# is_helmet_on = True

# print(worker_count +1)
# print(warker_name + "작업자")

# age_text = input("나이: 23 ")
# print(age_text, type(age_text))

# #str > int 변환 후 계산
# age = int(age_text)
# print(age + 5)

# s1 = int(input("1차: 20"))
# s2 = int(input("2차: 25"))
# print(f"평균:{s1+s2)/2}")

score = int (input("위험 점수 (0-100:20)"))
percent = score // 20
risk_text = "점수: 10 " + str(score)
s1 = int(input("작업자1:20"))
s2 = int(input("작업자2:50"))
print(f"평균: {(s1+2)/2}, 최대: {max(s1,s2)}")