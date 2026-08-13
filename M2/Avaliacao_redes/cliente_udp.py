import socket

HOST = "127.0.0.1"
PORTA = 5001

cliente = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

mensagem = "Olá, servidor UDP!"
cliente.sendto(mensagem.encode(),(HOST,PORTA))

resposta, endereco = cliente.recvfrom(1024)
print(f"Reposta do servidor:{resposta.decode()}")

cliente.close()