import subprocess

interface = "4"

command = f'tshark -i {interface} -f "ip" -T fields -e ip.src -e ip.dst -e frame.time -a duration:10 > traffic.csv'

print("Capturing only IP traffic...")
subprocess.run(command, shell=True)
print("Capture done!")