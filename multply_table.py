MAX_NUMBER = 12
#Print headers
print('   ', end=' ')
for i in range(1, MAX_NUMBER + 1):
    print(f'{i:3}', end=' ')
print()

# Print astrisks
print('   ', end=' ')
for i in range(1, MAX_NUMBER + 1):
    print('***', end=' ')
    print() #end header

#table
for i in range(1, MAX_NUMBER + 1):
    print(f'{i:2}: ', end=' ')
    for _ in range(1, MAX_NUMBER + 1):
        print(f'{i*_:3} ', end=' ')
    print()

    
