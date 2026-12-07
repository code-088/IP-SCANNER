#BY-nyoxs
import os
import socket
import threading
from concurrent.futures import ThreadPoolExecutor
from sys import platform

import customtkinter as ctk


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.geometry("600x400")
        self.resizable(height=False,width=False)
        self.configure(fg_color = "#FFFFFF")
        self.title("IP SCAN")

        self.network_info = ctk.CTkLabel(
            master=self,
            text=""
        )
        self.network_info.place(x= 15, y= 15)

        self.refresh_b = ctk.CTkButton(
            self,
            text="🔍",
            height=20,
            width=20,
            corner_radius=30,
            fg_color="#808080",
            hover_color="#C0C0C0",
            command= self.start_scan
        )
        self.refresh_b.place(x= 550,y= 15)

        self.header = ctk.CTkLabel(
            master=self,
            text="IP",
            corner_radius=30,
            fg_color="#C0C0C0",
        )
        self.header.place(x=65, y=50)

        self.header1 = ctk.CTkLabel(master=self,
            text="HOST NAME",
            corner_radius=30,
            fg_color="#C0C0C0"
        )
        self.header1.place(x=450, y=50)

        self.scan = ctk.CTkScrollableFrame(
            master=self,
            corner_radius=8,
            border_width= 0,
            fg_color= "#FFFFFF",
            height=500
        )
        self.scan.pack(
            padx= 2,
            pady= (80,2),
            fill= "both",
            expand = True
        )

    def start_scan(self):
          self.refresh_b.configure(state="disabled")
          for widget in self.scan.winfo_children():
            widget.destroy()

          self.ip = str(self.what_ip())
          self.network = self.ip.rsplit(".", 1)[0] + "."

          targets = [f"{self.network}{i}" for i in range(1, 255)]

          self.network_info.configure(text=f"{self.network}0/24 Taranıyor .")
          self.after(
              1000,
              lambda: self.network_info.configure(
                  text=f"{self.network}0/24 Taranıyor .."
              ),
          )
          self.after(
              2000,
              lambda: self.network_info.configure(
                  text=f"{self.network}0/24 Taranıyor ..."
              ),
          )
          self.after(
              3000,
              lambda: threading.Thread(
                  target=self.run_poll, args=(targets,), daemon=True
              ).start(),
          )
    def run_poll(self, targets):
        wolker_fn = self.ping_linux if platform == "linux" else self.ping_win32
        with ThreadPoolExecutor(max_workers=50) as e:
            e.map(wolker_fn,targets)
        self.network_info.configure(text= f"{self.network}0/24 Tarama Tamamlandı ✔")
        self.after(0, lambda: self.refresh_b.configure(state="normal"))
    def what_ip(self):
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as a:
            a.connect(("8.8.8.8", 80))
            return a.getsockname()[0]
    def ping_linux(self,ip: str):
        x = os.system(f"ping -c 1 -W 1 {ip} > /dev/null 2>&1")
        if x == 0:
            hn = self.check_hostn(ip)
            self.after(0, self.input_scan, ip, hn)
    def ping_win32(self,ip: str):
        x = os.system(f"ping -n 1 -w 1 {ip} >nul 2>&1")
        if x == 0:
            hn = self.check_hostn(ip)
            self.after(0, self.input_scan, ip, hn)
    def check_hostn(self, ip: str) -> str:
        try:
            return socket.gethostbyaddr(ip)[0]
        except (socket.herror, socket.gaierror):
            return "BİLİNMİYOR"
    def input_scan(self, ip, hostname):
        self.network_info.configure(text= f"{self.network}0/24 Taranıyor .")
        self.scan_output = ctk.CTkFrame(
            master=self.scan,
            fg_color="#FFFFFF",
            corner_radius=15,
            border_width=3,
            border_color="#D3D3D3"
        )
        self.scan_output.pack(
            fill = "x",
            pady = 10,
            padx = 2
        )
        self.output = ctk.CTkLabel(
            master=self.scan_output,
            text=f"{ip}"
        )
        self.output.pack(
            side = "left",
            pady = 10,
            padx = 50
        )

        self.output_hostname = ctk.CTkLabel(
            master=self.scan_output,
            text=f"{hostname}"
        )
        self.output_hostname.pack(
            side = "right",
            pady = 10,
            padx = 50
        )

if __name__ == "__main__":
    a = App()
    a.mainloop()
