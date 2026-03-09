import random

def beamMain(state, circle=1, verbose=False):
    start = tuple(state)
    target = start[::-1]
    n = len(state)
    even = n % 2 == 0
    colList = []
    
    
    for _ in range(circle):
        stateSearch = list(start)

        col = 0
        
        
        
        while tuple(stateSearch) != target:
            
            col += 1
            
            i = random.randrange(n-1)  # безопасный индекс

            temp = stateSearch[:]

            if not even:
                a = temp.pop(i)
                b = temp.pop(i)
                
                temp.insert(0, a)
                temp.append(b)
            else:
                
                a = temp.pop(i)
                b = temp.pop(i)
                temp.insert(0, b)
                temp.append(a)

            stateSearch = temp

            
            if verbose:
                print(stateSearch)
                
        colList.append(col)
        
    return colList