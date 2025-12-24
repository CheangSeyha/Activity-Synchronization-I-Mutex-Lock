import java.util.concurrent.locks.Lock;
import java.util.concurrent.locks.ReentrantLock;

class Bank implements Runnable {
    private static int balance = 0;
    // A Lock ensures only one thread can access the critical section at a time
    private static final Lock lock = new ReentrantLock();

    public void deposit() {
        balance += 100;
    }

    public void withdraw() {
        balance -= 100;
    }

    public int getValue() {
        return balance;
    }

    @Override
    public void run() {
        // Equivalent to "with Bank.lock:" in Python
        lock.lock();
        try {
            deposit();
            System.out.println("Value after deposit (" + Thread.currentThread().getName() + "): " + getValue());

            withdraw();
            System.out.println("Value after withdraw (" + Thread.currentThread().getName() + "): " + getValue());
        } finally {
            // Always unlock in a 'finally' block to prevent deadlocks if an error occurs
            lock.unlock();
        }
    }

    public static void main(String[] args) {
        Bank bankTask = new Bank();

        // Creating two threads to simulate concurrent access
        Thread t1 = new Thread(bankTask, "Thread-1");
        Thread t2 = new Thread(bankTask, "Thread-2");

        t1.start();
        t2.start();
    }
}