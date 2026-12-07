#BY NYOXS 28/11/2026
import os
from concurrent.futures import ThreadPoolExecutor
import socket
from colorama import Fore, Style, init
from sys import platform

init(autoreset=True)

class TWO:
  def __init__(self):
    self.İp_scan()

  def İp_scan(self):
    try:

      self.ip = str(self.what_ip())
      self.network = self.ip.rsplit(".",1)[0] + "."
      print(Fore.GREEN + f"Taranan Alt Ağ / Scanned Subnet {self.network}0/24")
      hedefler = [f"{self.network}{i}" for i in range(1, 255)]

      if platform == "linux":
        print(Fore.WHITE + "\nIP              | Host Name")
        print("-" * 35)

        with ThreadPoolExecutor(max_workers=50) as e:
          e.map(self.ping_linux, hedefler)

      elif platform == "win32":
        print(Fore.WRITE + f"\nIP             | Host Name")
        print("-" *35)

        with ThreadPoolExecutor(max_workers=50) as ex:
          ex.map(self.ping_win32, hedefler)

    except Exception as e:
      print(Fore.RED + "#EROR: Ip Taramasında Bir Sorun Oluştu / A problem occurred during IP scanning !!!")
      print(e)

  def what_ip(self):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
      s.connect(("8.8.8.8",80))
      return s.getsockname()[0]

  def ping_linux(self, ip: str):
    x = os.system(f"ping -c 1 -W 1 {ip} > /dev/null 2>&1")

    if x == 0:
      try:
        hostname = socket.gethostbyaddr(ip)[0]
      except socket.herror:
        hostname = "Bilinmiyor"

      print(Fore.YELLOW + f"{ip:<15} | {hostname}")

  def ping_win32(self, ip: str):
    x = os.system(f"ping -n 1 -w 1000 {ip} >nul 2>&1")

    if x == 0 :
      try:
        hostname = socket.gethostbyname(ip)[0]
      except socket.herror:
        hostname = "bilinmiyor"

    print(Fore.YELLOW + f"{ip:<15} | {hostname}")



if __name__ == "__main__":
  app = TWO()
