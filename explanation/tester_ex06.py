"""
직접 테스트해보기 - 간단한 예제들
"""

from ft_filter import ft_filter

print("=" * 50)
print("테스트 1: 숫자 거르기")
print("=" * 50)

# 3보다 큰 숫자만 남기기
numbers = [1, 2, 3, 4, 5, 6]
result = ft_filter(lambda x: x > 3, numbers)
print(f"원본: {numbers}")
print(f"결과: {result}")
print("→ 3보다 큰 것만 남음\n")


print("=" * 50)
print("테스트 2: 짝수만 남기기")
print("=" * 50)

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
result = ft_filter(lambda x: x % 2 == 0, numbers)
print(f"원본: {numbers}")
print(f"결과: {result}")
print("→ 2로 나눠떨어지는 것만 남음\n")


print("=" * 50)
print("테스트 3: 긴 단어만 남기기")
print("=" * 50)

words = ["고양이", "코끼리", "개", "나비"]
result = ft_filter(lambda w: len(w) > 2, words)
print(f"원본: {words}")
print(f"결과: {result}")
print("→ 글자수 2개 넘는 것만 남음\n")


print("=" * 50)
print("테스트 4: 빈 값 제거")
print("=" * 50)

data = [0, 1, "", "hello", False, True, None, "world"]
result = ft_filter(None, data)
print(f"원본: {data}")
print(f"결과: {result}")
print("→ 0, '', False, None 같은 거 다 사라짐\n")


print("=" * 50)
print("테스트 5: 'a' 들어간 단어만")
print("=" * 50)

words = ["cat", "dog", "bat", "fish"]
result = ft_filter(lambda w: 'a' in w, words)
print(f"원본: {words}")
print(f"결과: {result}")
print("→ 'a' 들어간 것만 남음\n")


print("=" * 50)
print("🎯 이제 직접 해보세요!")
print("=" * 50)
print("\n아래 빈 칸 채워서 테스트해보세요:\n")
print("# 10보다 작은 숫자만 남기기")
print("my_numbers = [5, 10, 15, 20, 3, 8]")
print("my_result = ft_filter(lambda x: x < 10, my_numbers)")
print("print(my_result)  # 예상: [5, 3, 8]\n")

# 실제 실행
my_numbers = [5, 10, 15, 20, 3, 8]
my_result = ft_filter(lambda x: x < 10, my_numbers)
print(f"정답: {my_result}\n")
