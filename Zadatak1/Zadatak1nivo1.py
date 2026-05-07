import time

def calculate_sum(n):
    total = 0
    for i in range(n + 1):
        total += i
    return total

def wrapper_calculate_sum(n):
    start_time = time.perf_counter()
    
    result = calculate_sum(n) 
    
    end_time = time.perf_counter()
    print(f"Izvrseno za {end_time - start_time:.6f} sekundi")
    
    return result

rez = wrapper_calculate_sum(1000000)