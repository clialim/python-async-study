# 동기식 프로그래밍
# 호출자(caller)가 피호출자(callee)를 기다림
# 동기 방식의 문제 -> (비효율성)대기하는 동안 다른 작업 처리 불가
# 대기 발생 -> 데이터를 가져올 때 (= I/O 작업)

import time


def hello():
    time.sleep(5)
    print("hello")


hello()
