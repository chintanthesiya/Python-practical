
import threading
import time

# Shared counter variable
counter = 0

# Creating a Lock object
lock = threading.Lock()

# Function executed by each thread
def increment_counter(thread_name):

    global counter

    for i in range(100000):

        # Acquire the lock
        lock.acquire()

        try:
            # Critical section
            counter = counter + 1

        finally:
            # Release the lock
            lock.release()

    print(thread_name, "completed execution")


# Creating four threads
t1 = threading.Thread(target=increment_counter,
                      args=("Thread 1",))

t2 = threading.Thread(target=increment_counter,
                      args=("Thread 2",))

t3 = threading.Thread(target=increment_counter,
                      args=("Thread 3",))

t4 = threading.Thread(target=increment_counter,
                      args=("Thread 4",))


# Starting all threads
t1.start()
t2.start()
t3.start()
t4.start()

# Waiting for all threads to complete
t1.join()
t2.join()
t3.join()
t4.join()

# Display final counter value
print("Final Counter Value:", counter)
