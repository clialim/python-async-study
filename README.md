# Python Async Programming Study

비동기 프로그래밍의 동작 원리를 이해하기 위해
동기, 블로킹, 코루틴, await, gather의 차이를 직접 코드로 실험한 학습 기록입니다.

## Files

- sync.py  
  → 동기 방식 실행 예제

- blocking.py  
  → 블로킹 I/O 예제

- async.py  
  → 코루틴 기본 구조

- await.py  
  → await 동작 실험

- gather.py  
  → asyncio.gather를 이용한 동시 실행 예제

## 학습 목표

- await의 정확한 역할 이해
- 이벤트 루프의 동작 방식 이해
- 동기 vs 비동기 실행 흐름 비교
- I/O bound 작업에서의 비동기 장점 확인

## 핵심 정리

- await는 코루틴을 일시 중단하고 이벤트 루프에 제어권을 넘긴다.
- 비동기는 여러 작업을 동시에 스케줄링하여 대기 시간을 줄인다.
- CPU bound 작업에서는 오히려 오버헤드가 발생할 수 있다.