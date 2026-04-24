import threading
import queue
import random
import time


def queue_example():
    print("\n--- Queue Example (Built-in) ---\n")

    q = queue.Queue(maxsize=5)

    def producer():
        for _ in range(10):
            item = random.randint(1, 100)
            q.put(item)
            print(f"[Queue] Produced: {item}")
            time.sleep(1)

    def consumer():
        for _ in range(10):
            item = q.get()
            print(f"[Queue] Consumed: {item}")
            q.task_done()
            time.sleep(2)

    t1 = threading.Thread(target=producer)
    t2 = threading.Thread(target=consumer)

    t1.start()
    t2.start()

    t1.join()
    t2.join()



def bounded_buffer_example():
    print("\n--- Bounded Buffer Example ---\n")

    buffer = []
    BUFFER_SIZE = 5

    lock = threading.Lock()
    condition = threading.Condition(lock)

    def producer():
        for _ in range(10):
            item = random.randint(1, 100)

            with condition:
                while len(buffer) == BUFFER_SIZE:
                    condition.wait()

                buffer.append(item)
                print(f"[Buffer] Produced: {item}")

                condition.notify()

            time.sleep(1)

    def consumer():
        for _ in range(10):
            with condition:
                while len(buffer) == 0:
                    condition.wait()

                item = buffer.pop(0)
                print(f"[Buffer] Consumed: {item}")

                condition.notify()

            time.sleep(2)

    t1 = threading.Thread(target=producer)
    t2 = threading.Thread(target=consumer)

    t1.start()
    t2.start()

    t1.join()
    t2.join()



if __name__ == "__main__":
    queue_example()
    bounded_buffer_example()