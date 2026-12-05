# 학생 클래스
class Student:

    def __init__(self, name: str) -> None:
        self.__name: str = name
        self.__enrolled_lecture: list[str] = []

    @property
    def name(self) -> str:
        return self.__name

    @property
    def enrolled_lecture(self) -> list[str]:
        return self.__enrolled_lecture.copy()

    # 학생의 수강 강의 목록에 강의 추가
    def add_lecture(self, lecture_title: str) -> None:
        self.__enrolled_lecture.append(lecture_title)


# 강의 클래스
class Lecture:

    def __init__(self, title: str, capacity: int) -> None:
        self.__title: str = title
        self.__capacity: int = capacity
        self.__students: list[Student] = []

    @property
    def title(self) -> str:
        return self.__title

    @property
    def capacity(self) -> int:
        return self.__capacity

    @property
    def students(self) -> list[Student]:
        return self.__students.copy()

    # 수강 신청
    def enroll(self, student: Student) -> None:

        # 정원 검사
        if len(self.__students) >= self.__capacity:
            print(f"{self.__title} 정원 마감")
            return

        # 중복 신청 검사
        if student in self.__students:
            print("이미 신청한 강의입니다.")
            return

        # 강의 객체에 학생 추가
        self.__students.append(student)

        # 학생 객체에 강의 제목 추가
        student.add_lecture(self.__title)

        print(f"{student.name} 님이 {self.__title} 신청 완료")

    # 강의 정보
    def print_lecture_info(self) -> None:
        print(
            f"{self.__title} - "
            f"정원: {self.__capacity}명 "
            f"현재: {len(self.__students)}명"
        )


# 학생 객체 생성
hong: Student = Student("홍길동")
kim: Student = Student("김철수")

# 강의 객체 생성
python_lecture: Lecture = Lecture("파이썬 강의", 30)
java_lecture: Lecture = Lecture("자바 강의", 25)

# 수강 신청
python_lecture.enroll(hong)
java_lecture.enroll(hong)
java_lecture.enroll(kim)

# 강의 정보 출력
python_lecture.print_lecture_info()
java_lecture.print_lecture_info()

# 강의별 학생 조회
for student in python_lecture.students:
    print(student.name)

# 학생별 수강 강의 조회
print(hong.enrolled_lecture)
print(kim.enrolled_lecture)
