import random

def parallelMain(state, circle, verbose=False):

    colList = []
    
    n = len(state)
    even = n % 2 == 0
    target = state[::-1]


    
    
    for _ in range(circle):
        col = 0
        
        
        new_states=[]
        order = random.sample(range (n-1), n-1)
        col+=1
        for i in order:
        
            temp = state[:]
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
                    
                    
        states = new_states
        
        
        while target not in states:
            col += 1
            
            # Без выхода за границы списка
            order = random.sample(range (n-1), n-1)  # безопасные индексы для i и i+1
            
            
            new_states=[]
            
            for state, i in zip(states, order):
            
                temp = state[:]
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
                    
                    
            states = new_states
            
            
            if verbose:
                print(states)
                
            
            

        colList.append(col)

    return colList