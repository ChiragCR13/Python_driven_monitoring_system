import pygetwindow
import subprocess
browser = ["Chrome" , "Microsoft" , "Firefox" , "Explorer"]
#Process of start running as soon as system is started can be added
window = (pygetwindow.getActiveWindowTitle())

process = subprocess.Popen(["Python" , "triggeridea.py"])
i = 0
while True:
    window = pygetwindow.getActiveWindowTitle()
    if window and (all(keyword not in window for keyword in browser)) and type(process.poll())!=int:
        process.terminate()
        process.wait()
        if (i!=0):
           print("Sender script is ready to run now")
           proc = subprocess.Popen(["Python" , "sender.py"])
           proc.wait()
    elif  window and (any(keyword in window for keyword in browser)) and type(process.poll())==int:
        process = subprocess.Popen(["Python" , "triggeridea.py"])  
        i+=1
    
    
           