import socket

HOST = "127.0.0.1"
PORTA = 5000

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind((HOST,PORTA))
servidor.listen(1)

print(f"Servidor TCP aguardando conexão em {HOST}:{PORTA}...")

conexao, endereco = servidor.accept()
print(f"Cliente conectado: {endereco}")

dados = conexao.recv(1024)
print(f"Mensagem recebida: {dados.decode()}")

resposta = "Mensagem recebida via TCP."
conexao.sendall(resposta.encode())

conexao.close()
servidor.close()