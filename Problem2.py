import threading

# Semaphores for ordering
after_H = threading.Semaphore(0)
after_E = threading.Semaphore(0)
after_L = threading.Semaphore(0)

# Shared output list to capture result (optional)
output = []

def print_H_E():
    print("H", end="", flush=True)
    output.append("H")
    after_H.release()       # Signal H is done
    print("E", end="", flush=True)
    output.append("E")
    after_E.release()       # Signal E is done

def print_L():
    # Wait for both H and E to finish
    after_H.acquire()
    after_E.acquire()
    print("L", end="", flush=True)
    output.append("L")
    print("L", end="", flush=True)
    output.append("L")
    after_L.release()       # Signal L is done

def print_O():
    after_L.acquire()
    print("O", end="", flush=True)
    output.append("O")
    print()  # newline

# Main
if __name__ == "__main__":
    # Create threads
    t1 = threading.Thread(target=print_H_E)
    t2 = threading.Thread(target=print_L)
    t3 = threading.Thread(target=print_O)

    # Start in any order (synchronization enforces sequence)
    t2.start()
    t3.start()
    t1.start()

    # Wait for all
    t1.join()
    t2.join()
    t3.join()

    # Verify output
    result = ''.join(output)
    print(f"Output: '{result}'")
    assert result == "HELLO", f"Expected 'HELLO', got '{result}'"
    print("Correct! Printed 'HELLO' exactly once in order.")
