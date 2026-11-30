"""practice task (4 marks)
Scenario: College Report Generation System
Write a program with these requirements:
1. Create a function generate_marksheet() that:
   - Prints "Marksheet Generation Started".
   - Waits for 3 seconds using time.sleep().
   - Prints "Marksheet Generated".
2. Create a function send_notification() that:
   - Prints "Notification Sending Started".
   - Waits for 2 seconds.
   - Prints "Notification Sent".
3. Create two threads using threading.Thread().
4. Start both threads using start().
5. Use join() to wait for both threads.
6. Finally, print "College Processing Completed"."""
from threading import Thread
import time
def generate_marksheet():
    print("Marksheet Generation Started...")
    time.sleep(3)
    print("Marksheet Generated...")
def send_notification():
    print("Notification Sending Started...")
    time.sleep(2)
    print("Notification Sent...")
t1=Thread(target=generate_marksheet)
t2=Thread(target=send_notification)
t1.start()
t2.start()
t1.join()
t2.join()
print("College Processing Completed...")