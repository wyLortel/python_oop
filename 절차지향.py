# 온라인 강의를 수강하는 예시
# 절차 지향 코드

# 전역 변수들 (모든 함수가 공유하므로 관리에 주의)
python_title = "파이썬으로 시작하는 프로그래밍"
python_capacity = 30
python_student = []

java_title = "자바 기초부터 실전까지"
java_capacity = 25
java_student = []


def printLectureInfo(lecture_name):
    if lecture_name == "python":
        print(f"{python_title} - 정원: {python_capacity}명 현재: {len(python_student)}명")

    elif lecture_name == "java":
        print(f"{java_title} - 정원: {java_capacity}명 현재: {len(java_student)}명")

    else:
        print("존재하지 않는 강의입니다.")


def enroll(student_name , lecture_name):
    if lecture_name == "python":
        if len(python_student) >= python_capacity:
            print("파이썬 강의 정원 마감")
            return

        python_student.append(student_name)
        print(f"{student_name} 님이 파이썬 강의 신청 완료")

    elif lecture_name == "java":
        #실수로 자바 인데 파이썬 정원체크
        if len(java_student) >= python_capacity:
              print("자바 강의 정원 마감")
              return
        java_student.append(student_name)
        print(f"{student_name} 님이 자바 강의 신청 완료")

#사용 예 (문제 발생)
enroll("홍길동" , "python")
enroll("홍길동" , "java")
printLectureInfo("python")
printLectureInfo("java")


"""
자바 강의 신청 시 실수로 파이썬 정원을 체크하는 버그 발생
만일 자바 강의 신청 시 실수로 파이선 신청학생 목록을 업데이트 한다면 ?
전역 변수가 많아지면 이런 실수가 쉽게 일어나기 쉽고 발견하기 쉬움
"""
