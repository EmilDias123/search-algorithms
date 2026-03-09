import random

def depthMain(state, circle, verbose=False):

    start = tuple(state)
    target = start[::-1]

    n = len(state)
    even = n % 2 == 0

    colList = []
    
    for _ in range(circle):
        

        stateSearch = list(start)
        col = 0

        while True:
            
            col += 1
            
            new_states=[]
            
            for i in range(0,n-1):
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
                    
                new_states.append(temp)
                
            if verbose:
                print(stateSearch)
            
            if any(tuple(s) == target for s in new_states):
                break
            
            stateSearch = random.choice(new_states)

        colList.append(col)
        

    return colList