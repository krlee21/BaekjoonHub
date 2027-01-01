
N , K = map(int, input().split())

def josephus_permutation(N, K):
    people = list(range(1, N + 1))  
    result = []
    index = 0

    while people:
        index = (index + K - 1) % len(people)  
        result.append(people.pop(index))  

    return result



print("<" + ", ".join(map(str, josephus_permutation(N, K))) + ">")
