import paramiko
import getpass

host = input("Target IP: ")
user = input("Username: ")
passwd = getpass.getpass("Password: ")

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

client.connect(host, username=user, password=passwd)

print("[+] Connected to SSH")

while True:

    command = input("Qual comando você quer executar? ")

    if command.lower() == "exit":
        break

    stdin, stdout, stderr = client.exec_command(command)

    output = stdout.read().decode()
    error = stderr.read().decode()

    if output:
        print(output)

    if error:
        print("Erro:", error)

client.close()
print("[+] Connection closed")