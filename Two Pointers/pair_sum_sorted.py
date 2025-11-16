def pair_sum_sorted(num : list[int] ,target : int)-> list[int]:
    n = len(num)
    for i in range (n):
        for j in range (i+1,n):
            if num[i] + num[j] == target :
                return[i,j]
    return []
