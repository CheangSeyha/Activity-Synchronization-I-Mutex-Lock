import threading
import time
import random

# Buffer constants
BUFFER_SIZE = 100
EMPTY = None

# Shared buffer
buffer = [EMPTY] * BUFFER_SIZE

# Semaphores
empty = threading.Semaphore(BUFFER_SIZE)   # 100 empty slots
full = threading.Semaphore(0)              # 0 filled slots
mutex = threading.Semaphore(1)             # mutual exclusion

# Helper to find two consecutive empty slots
def find_consecutive_empty():
    for i in range(BUFFER_SIZE - 1):
        if buffer[i] is EMPTY and buffer[i + 1] is EMPTY:
            return i
    return -1  # should not happen if empty >= 2

# Helper to find two consecutive filled slots
def find_consecutive_filled():
    for i in range(BUFFER_SIZE - 1):
        if buffer[i] is not EMPTY and buffer[i + 1] is not EMPTY:
            return i
    return -1  # should not happen if full >= 2

# Producer thread
def producer(producer_id):
    pair_num = 0
    while True:
        # Produce a pair
        p1 = f"P{producer_id}-{pair_num}-A"
        p2 = f"P{producer_id}-{pair_num}-B"
        pair_num += 1

        # Wait for 2 empty slots
        empty.acquire()
        empty.acquire()

        # Critical section: place pair
        mutex.acquire()
        idx = find_consecutive_empty()
        if idx == -1:
            # Should not happen due to semaphores
            mutex.release()
            full.release()
            full.release()
            continue
        buffer[idx] = p1
        buffer[idx + 1] = p2
        print(f"Producer {producer_id} placed pair at [{idx}, {idx+1}]: ({p1}, {p2})")
        mutex.release()

        # Signal 2 filled slots
        full.release()
        full.release()

        time.sleep(random.uniform(0.1, 0.5))  # simulate production time

# Consumer thread (only one)
def consumer():
    shipped = 0
    while True:
        # Wait for 2 filled slots
        full.acquire()
        full.acquire()

        # Critical section: remove pair
        mutex.acquire()
        idx = find_consecutive_filled()
        if idx == -1:
            mutex.release()
            empty.release()
            empty.release()
            continue
        p1 = buffer[idx]
        p2 = buffer[idx + 1]
        buffer[idx] = EMPTY
        buffer[idx + 1] = EMPTY
        print(f"Consumer shipped pair from [{idx}, {idx+1}]: ({p1}, {p2})")
        shipped += 1
        mutex.release()

        # Signal 2 empty slots
        empty.release()
        empty.release()

        time.sleep(random.uniform(0.2, 0.6))  # simulate shipping time

        # Optional: stop after N pairs (for demo)
        if shipped >= 10:
            print("Consumer finished shipping 10 pairs.")
            break

# Main
if __name__ == "__main__":
    # Start 2 producer threads and 1 consumer
    prod1 = threading.Thread(target=producer, args=(1,), daemon=True)
    prod2 = threading.Thread(target=producer, args=(2,), daemon=True)
    cons = threading.Thread(target=consumer)

    prod1.start()
    prod2.start()
    cons.start()

    cons.join()  # Wait for consumer to finish
    print("Simulation ended.")
