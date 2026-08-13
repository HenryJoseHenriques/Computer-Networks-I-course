import socket 

HOST = "127.0.0.1"
PORTA = 50000

servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor.bind((HOST,PORTA))

print(f"Servidor UDP aguardando datagrama em {HOST}:{PORTA}...")

dados, endereco = servidor.recvfrom(1024)
print(f"Mensagem recebida de {endereco}:{dados.decode()}")

resposta = "Mensagem recebida via UDP"
servidor.sendto(resposta.encode(),endereco)

servidor.close()