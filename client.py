import socket
import threading
addr = socket.gethostbyname(socket.gethostname())
client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
t_port = 5000
c_port = 0
def sender():
    while True:
        msg = input("Enter a message (type !q to quit): ").encode('utf-8')
        client.send(msg)
def receiver():
    while True:
        recv = client.recv(4096)
        recv = recv.decode('utf-8')
        print()
        print(recv)



#TODO: Add a sender and receiver with threads
def main():
    client.connect((addr,t_port)) #Target host. We cannot put it into sender() to prevent the other thread from running simultaneously
    print("Starting client....")
    threading.Thread(target=sender).start()
     #we wait till server sends to client.
    threading.Thread(target=receiver).start()
main()