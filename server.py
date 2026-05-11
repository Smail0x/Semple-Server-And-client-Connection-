from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64
import socket, time



######################################################################################################################################################################
#                                                                                                                                                                    #
#           We Create This Server To Connect The Client On Encryption But NOt Secure On Real Word If You Want You Encryptr Date Use RSA (Public Key And Privedt Key) #       #
#                                                                                                                                                                    #
######################################################################################################################################################################

def encrypt(message, key):
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(message.encode(), AES.block_size))
    return cipher.iv, ciphertext

def decrypt(iv, ciphertext, key):
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return plaintext.decode()


def server(host, port):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    print(f"\n[#] Server is listening on IP  {host}  Port {port} ....\n")
    server_socket.listen(5)
    while True:
        con, addr = server_socket.accept()
        print(f'client {addr[0]} port {addr[1]} connected on the server\n')
        print(f'[+] Intilaze Connection Secure.......\n')
        while con:
            server_socket.listen()
            #Reseve Encrypt Massge And Keys    
            key = base64.b16decode(con.recv(1024))
            ciptext = base64.b16decode(con.recv(1024))
            vii = base64.b16decode(con.recv(1024))
            if key and ciptext and vii != True:
                # Decrypt Massge
                massege_dec = decrypt(vii, ciptext, key)
                print(f'Black # {massege_dec}')
                massege = input('\n>> ')

                # Generate a random 16-byte key (AES-128) And Encrypt The Massge
                gen_key = get_random_bytes(16)
                gen_vi, gen_ciptext = encrypt(message=massege, key=gen_key)
                base64key    = base64.b16encode(gen_key)
                base64citext = base64.b16encode(gen_ciptext)
                base64vi     = base64.b16encode(gen_vi)

                #Send Keys And Messages
                con.sendall(base64key)
                time.sleep(1)
                con.sendall(base64citext)
                time.sleep(1)
                con.sendall(base64vi)
            else:
                print(f'[+] Some Thing been Connection Note Intialize ............\n')
                con.close()

server(host='192.168.56.1', port=4444)

