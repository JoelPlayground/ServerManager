#This task is to make a IPC chatroom, the server is the middleman
#The server should handle: Connecting to all clients, a list of filter words and a reply
import socket
import threading
import re
home = (socket.gethostbyname(socket.gethostname()),5000)
SERVER = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
SERVER.bind(home)
USER_LIST = {}
CLIENT_SOCKET= []
DISCONNECT = "!q"
global USERID
global STOP
bad_list = ['ugly','idiot','newbie']
def client(name,addr):
    conn= 0
    while conn ==0:
        STOP = 0
        msg = name.recv(4096).decode('utf-8')
        uuid = USER_LIST.get(addr)
        for words in bad_list:
            check = re.search(f"{words}",msg)
            if check:
                name.send("Illegal message detected!".encode('utf-8'))
                STOP =1

        msg = f"{uuid}: {msg}" #TODO: Add blacklist and iterate them.
        print(msg)
        if msg == '!q':
            name.close()
            CLIENT_SOCKET.remove(name)
            conn =1
        for target in CLIENT_SOCKET:
            if target != SERVER and STOP != True:
                target.send(msg.encode('utf-8'))


def main():
    SERVER.listen()
    USERID = 0
    print(f"Server started at {home}")
    while True:
        name,addr = SERVER.accept() #There will be more than 1 accepted client, this needs to be handled.
        USERID +=1
        USER_LIST[addr] = f"{USERID:09d}"
        CLIENT_SOCKET.append(name) #Assign client socket object to a list to later on server send() command
        threading.Thread(target=client,args=(name,addr)).start()
        print(f"User {USERID:09d} has joined the channel")
        print(f"Number of clients = {threading.active_count()-1}")
main()