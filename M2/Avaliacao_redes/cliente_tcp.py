import socket

HOST = "127.0.0.1"
PORTA = 5000

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST,PORTA))

mensagem = "Olá, servidor TCP!"
cliente.sendall(mensagem.encode())

resposta = cliente.recv(1024)
print(f"Resposta do servidor: {resposta.decode()}")

cliente.close()