list = [90,120, 250, 310, 480, 560, 700]
num = 790

def vet_can(list, num):
    n = len(list)
    result = []
    for i in range(0,n):
        for j in range(i+1, n):
            if list[i] + list[j] == num:
                result.append((i,j))
                
    return result


print(f"Vị trí đầu tiên là: {vet_can(list, 790)}")


def find_pair_sum_sorted(list, num):
    left = 0
    right = len(list) - 1
    result = []
    while left < right:
        if list[left] + list[right] == num:
            result.append((left,right))
        if list[left] + list[right] > num:
            right = right-1

        else:
            left += 1
    return result

print(f"Vị trí đầu tiên làa: {find_pair_sum_sorted(list, 790)}")


def find_pair_sum_hash_dem(list, num):
    seen = {}
    n = len(list)
    for j in range(0, list):
        need = num - list[j]
        if need in seen:
            return seen[need], j
        seen[list[j]] = j
    return None

print(find_pair_sum_hash_dem(list,790))
        