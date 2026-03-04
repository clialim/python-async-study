import asyncio


async def hello():
    print("hello")


coro1 = hello()
coro2 = hello()


async def main():
    await asyncio.gather(coro1, coro2)


asyncio.run(main())

"""[정리]
1. 코루틴은 await를 통해 실행을 일시 중단하고 재개할 수 있는 함수이다.
2. 비동기는 한 작업이 끝날 때까지 기다리지 않고, 다른 작업을 수행할 수 있게 하는 실행 방식이다.
3. asyncio.gather()는 여러 코루틴을 동시에 실행되도록 스케줄링하고, 모두 완료될 때까지 기다리는 함수이다.
"""
