
def widthMain(state, circle, verbose=False):
    
    target = state[::-1]
    
    n = len(state)
    even = n % 2 == 0
    colList = []

    for _ in range(circle):
        states = [state[:]]
        col = 0
        
        while target not in states:
            col+=1
            
            new_state = []
            
            # Генерация новых состояний с in-place перестановкой
            for stat in states:  # безопасные индексы для i и i+1
                for i in range(len(stat)-1):
                    temp = stat[:]  # создаём один новый список для этого варианта
                    
                    if not even:
                    # Прямой метод: i элемент в начало, i+1 в конец
                        a = temp.pop(i)
                        b = temp.pop(i)
                        
                        temp.insert(0, a)
                        temp.append(b)
                    else:
                        a = temp.pop(i)
                        b = temp.pop(i)
                        temp.insert(0, b)
                        temp.append(a)
                        
                    new_state.append(temp)
    
                    if verbose:
                        print(temp)
                        
            states = new_state
            
        colList.append(col)
    return colList