import socket
import argparse
import sys
import threading
import queue
import time
from colorama import init , Fore
import os

init()

green = Fore.GREEN
red = Fore.RED

argparse = argparse.ArgumentParser(description='python portscanner.py -d domain STARTING PORT END PORT')
argparse.add_argument("-d","--domain",help='write domain of a target')
argparse.add_argument("-s","--sport",help='write staring port')
argparse.add_argument("-e","--eport",help='write end port')
argparse.add_argument("-t","--thread",help='threads')

args = argparse.parse_args()

domain = socket.gethostbyname(args.domain)



if not domain:
    print("Please mentioned domain which want you to scan")

q = queue.Queue()


def get_banner(port ,s):
    try:
        
        return s.recv(1024).decode()
    except:
        return print("NOT FOUND")

def process(threads):
    while True:

        port = q.get() 
        s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        s.settimeout(1)
        con = s.connect_ex((domain,port))
        if not con:
            banner = get_banner(port ,s)
            
            print(f"{green}[+] PORT IS OPEN {port}    {banner}".format(port))
        s.close()
        q.task_done()
        


start_time = time.time() 

for i in range(int(args.thread)):
    t =threading.Thread(target=process,args=(i,))
    t.start()


for j in range(int(args.sport),int(args.eport)+1):
    q.put(j)

q.join()

end_time = time.time()

print("[+] {}".format(end_time - start_time))

os._exit(1)

