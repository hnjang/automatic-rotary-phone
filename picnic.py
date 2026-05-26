import sys
from pprint import pprint

input_data = []

def countPairings_v1(taken, case_idx):
    global input_data
    
    first_free = -1
    for i in range(input_data[case_idx][0]):
        if not taken[i]:
            first_free = i
            break
            
    # if every student has a mate, it means we found one combination.
    if first_free == -1:
        #print('Completed')
        return 1
    
    result = 0
    for i in range(input_data[case_idx][0]):
        for j in range(i+1, input_data[case_idx][0]):
            if (not taken[i]) and (not taken[j]) and (input_data[case_idx][2][i][j]):
                taken[j] = taken[i] = True
                #print('Matched. %d %d'%(first_free,i))
                result += countPairings_v1(taken, case_idx)
                taken[j] = taken[i] = False
    return result

def countPairings(taken, case_idx):
    global input_data
    
    first_free = -1
    for i in range(input_data[case_idx][0]):
        if not taken[i]:
            first_free = i
            break
            
    # if every student has a mate, it means we found one combination.
    if first_free == -1:
        #print('Completed')
        return 1
    
    result = 0
    for i in range(first_free+1, input_data[case_idx][0]):
        if (not taken[i]) and (input_data[case_idx][2][first_free][i]):
            taken[first_free] = taken[i] = True
            #print('Matched. %d %d'%(first_free,i))
            result += countPairings(taken, case_idx)
            taken[first_free] = taken[i] = False
    return result

input_cnt = int(input()) # number of input case
for i in range(input_cnt):
    n, m = [int(__) for __ in input().split()]
    pairs = [int(__) for __ in input().split()]
    pairs_matrix = [[False for _ in range(n)] for _ in range(n)]
    #pprint(pairs_matrix)
    while True:
        if len(pairs)==0: break
        p1 = pairs.pop()
        p2 = pairs.pop()
        #print('p1, p2: %d %d'%(p1, p2))
        pairs_matrix[p1][p2] = True
        pairs_matrix[p2][p1] = True
        #pprint(pairs_matrix)
    input_data.append([n, m, pairs_matrix])
    
for i in range(input_cnt):
    #print('Case #%d'%i)
    taken = [False for __ in range(input_data[i][0])]
    n = input_data[i][0]
    
    # version 1 implementation
    comb = countPairings_v1(taken, i) // (n//2*(n//2 -1)) if n >= 4 else countPairings_v1(taken, i)

    # version 2 implementation
    #comb = countPairings(taken, i)
    print(comb)