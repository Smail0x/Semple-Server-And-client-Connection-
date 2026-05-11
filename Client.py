from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64
import socket, time



######################################################################################################################################################################
#                                                                                                                                                                    #
#           We Create This Client To Connect The Server On Encryption But NOt Secure On Real Word If You Want You Encryptr Date Use RSA (Public Key And Privedt Key) #       #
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


def client(host, port):
    client_ = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client_.connect((host, port))
    print (f'[#] Connect With {host} On Port {port}')
    while True:

        # Generate a random 16-byte key (AES-128)
        key = get_random_bytes(16)
        mes = input('>> ')
        # Encrypt Massge 
        vi, citxt = encrypt(message=mes, key=key)
        base64key    = base64.b16encode(key)
        base64citext = base64.b16encode(citxt)
        base64vi     = base64.b16encode(vi)
        # Send Encrypt Massge And Keys
        client_.sendall(base64key)
        time.sleep(1)
        client_.sendall(base64citext)
        time.sleep(1)
        client_.sendall(base64vi)
        
        # Reseve The Key And Massge
        key = base64.b16decode(client_.recv(1024))
        ciptext = base64.b16decode(client_.recv(1024))
        vii = base64.b16decode(client_.recv(1024))
        # Decrypt Massge
        massege_dec = decrypt(vii, ciptext, key)
        print(f'Ghost #  {massege_dec}')
        
client(host='192.168.56.1', port=4444)
