t = int(input())

for _ in range(t):
    n = int(input())
    parents = [int(x) for x in input().split()]
    colours = input()

    balance = [0 for _ in range(n)]

    remember = {}
    count = 0
    for i in range(n - 1, -1, -1):
        if i != 0:
            if parents[i - 1] in remember:
                remember[parents[i - 1]].append(i)
            else:
                remember[parents[i - 1]] = [i]
        
        if colours[i] == 'W':
            if (i + 1) in remember:
                '''if len(remember[i + 1]) == 1:
                    kid_balance = balance[remember[i + 1][0]]
                    balance[i] = kid_balance + 1
                else:
                    kid_balance_1 = balance[remember[i + 1][0]]
                    kid_balance_2 = balance[remember[i + 1][1]]
                    balance[i] = kid_balance_1 + kid_balance_2 + 1'''
                sex = remember[i + 1]
                balances_kids_sum = sum([balance[x] for x in sex])
                balance[i] = balances_kids_sum + 1
            else:
                balance[i] = 1  
            if balance[i] == 0:
                count += 1
        if colours[i] == 'B':
            if (i + 1) in remember:
                '''if len(remember[i + 1]) == 1:
                    kid_balance = balance[remember[i + 1][0]]
                    balance[i] = kid_balance - 1
                else:
                    kid_balance_1 = balance[remember[i + 1][0]]
                    kid_balance_2 = balance[remember[i + 1][1]]
                    balance[i] = kid_balance_1 + kid_balance_2 - 1'''
                sex = remember[i + 1]
                balances_kids_sum = sum([balance[x] for x in sex])
                balance[i] = balances_kids_sum - 1
            else:
                balance[i] = -1
            if balance[i] == 0:
                count += 1
    print(count)
                
