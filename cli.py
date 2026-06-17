import socket

client=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 12345))


msg=input("შეიყვანეთ (რაოდენობა საიდან სად) მაგ [10 USD EUR]: ")

client.send(msg.encode('utf-8'))

response = client.recv(1024).decode('utf-8')
print(f"\nპასუხი სერვერისგან:{response}")

client.close()