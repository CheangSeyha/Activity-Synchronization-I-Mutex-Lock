public class Main {
    public static void main(String[] args) {
        // Create one instance of the Bank task
        Bank bankInstance = new Bank();

        // Initialize threads and assign the bank task to them
        Thread t1 = new Thread(bankInstance, "Thread1");
        Thread t2 = new Thread(bankInstance, "Thread2");
        Thread t3 = new Thread(bankInstance, "Thread3");

        // start() begins execution (calls the run() method in Bank class)
        t1.start();
        t2.start();
        t3.start();

        try {
            // join() tells the main thread to wait for these threads to finish
            t1.join();
            t2.join();
            t3.join();
        } catch (InterruptedException e) {
            System.out.println("Main thread was interrupted.");
        }

        System.out.println("Final balance: " + bankInstance.getValue());
    }
}