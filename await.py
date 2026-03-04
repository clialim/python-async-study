# await 키워드 = I/O 대기가 발생하는 순간, 실행권을 양보하는 키워드
import asyncio
import time


# 동기식 -> 약 6초
def task_a():
    print("A 시작")
    time.sleep(3)
    print("A 끝")


def task_b():
    print("B 시작")
    time.sleep(3)
    print("B 끝")


# 비동기식
async def coro_a():
    print("A시작")
    await asyncio.sleep(3)
    print("A 끝")


async def coro_b():
    print("B시작")
    await asyncio.sleep(3)
    print("B 끝")


async def main():
    a = coro_a()
    b = coro_b()
    await asyncio.gather(a, b)


print("==== 동기 실행 ====")
sync_start = time.time()
task_a()
task_b()
sync_end = time.time()
print(f"{(sync_end - sync_start):.2f} 초")

print("==== 비동기 실행 ====")
async_start = time.time()
asyncio.run(main())
async_end = time.time()
print(f"{(async_end - async_start):.2f} 초")

# [정리]
# 1. await는 현재 코루틴을 일시 중단하고 이벤트 루프에 제어권을 넘긴다.
# 2. await는 대기 시간이 발생하는 비동기 함수(코루틴) 앞에 붙인다.
# 3. 대기 시간 동안 다른 코루틴이 실행되어, 프로그램의 전체 대기 시간을 줄일 수 있다.

# 비동기 방식의 단점
# 1. 여러 코루틴을 동시에 실행하면 완료 순서를 예측하기 어렵다.
# 2. CPU 작업 등 비동기에 적합하지 않은 경우 오히려 오버헤드가 증가할 수 있다.
# -> 따라서 이벤트 루프의 동작 원리를 이해하고 사용해야 한다.
