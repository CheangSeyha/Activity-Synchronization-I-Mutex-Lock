import threading
import time

class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.lock = threading.Lock()

# def transfer(source, target, amount):
#     print(f"Attempting transfer: {source.name} -> {target.name} (${amount})")

def transfer(source, target, amount):
    first, second = (source, target) if source.name < target.name else (target, source)
    
    with first.lock:
        with second.lock:
            source.balance -= amount
            target.balance += amount


    with source.lock:
        print(f"  [LOCKED] {source.name} by {threading.current_thread().name}")
        
        time.sleep(1) 
        
        print(f"  [WAITING] {threading.current_thread().name} is trying to lock {target.name}...")
        with target.lock:
            source.balance -= amount
            target.balance += amount
            print(f"  [SUCCESS] Transfer complete!")

acc1 = Account("Account_1", 1000)
acc2 = Account("Account_2", 1000)

t1 = threading.Thread(target=transfer, args=(acc1, acc2, 100), name="Thread-A")

t2 = threading.Thread(target=transfer, args=(acc2, acc1, 50), name="Thread-B")

print("--- Starting Simulation (Expect a freeze) ---")
t1.start()
t2.start()

t1.join()
t2.join()
print("This line will never be reached.")