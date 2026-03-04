# 비동기 프로그래밍
# 동기 프로그래밍에서 발생한 대기시간동안 다른 작업을 할 수 있게 하는 프로그래밍 방식
# asyncio 표준라이브러리
# Async + IO -> I/O (Input/Output) 작업에서 발생하는 대기 시간 동안 비동기

import asyncio


# 비동기용 함수 (= 코루틴 함수)
async def hello():
    print("hello")


# 비동기 함수는 호출()해도 즉시 실행 되지 않고, 코루틴 생성 (coroutine)
# 코루틴 = 여러개가 같이 동작하는 함수
# coroutine = hello()
# print(coroutine)

# 비동기 함수를 실행
coroutine = hello()
asyncio.run(coroutine)
# 더 짧은 방식 -> asyncio.run(hello())


# [정리]
# 1. async def로 정의하면, 코루틴 함수를 생성한다.
# 2. 코루틴 함수를 호출()하면, (즉시 실행되지 않고) 코루틴을 생성한다.
# 3. 코루틴은 동시에 같이 실행되기 위한 함수이다.
