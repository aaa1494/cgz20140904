import customtkinter as ctk
import socket,threading,random
from tkinter import StringVar,messagebox
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")
client_sock = None
is_connected = False
po = random.randint(1024,49151)
root = ctk.CTk()
root.geometry("700x490")
root.title("[aaaTools:CTk]HelloChat")
root.resizable(False,False)
text = StringVar()
q = StringVar()
add = StringVar()
def work():
  tb.configure(state="normal")
  tb.insert("end",text.get())
  tb.configure(state="disabled")
def work1():
  tb.configure(state="normal")
  tb.insert("end",add.get())
  tb.configure(state="disabled")
def work2():
  tb.configure(state="normal")
  tb.insert("end",q.get())
  tb.configure(state="disabled")
def s():
  def server():
    try:
      server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
      server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
      server.bind(("0.0.0.0", po))
      server.listen()
      while True:
        conn, addr = server.accept()
        text.set(f"[系统]:{addr}已连接\n")
        root.after(0,work)
        def recv_single():
          nonlocal conn,addr
          while True:
            try:
              recv_data = conn.recv(1024)
              if not recv_data:
                add.set(f"[系统]:{addr}已断开\n")
                root.after(0,work1)
                break
              add.set(f"{addr}:" + recv_data.decode("utf-8") + "\n")
              root.after(0,work1)
            except:
              add.set(f"[系统]:{addr}连接异常\n")
              root.after(0,work1)
              break
          conn.close()
        threading.Thread(target=recv_single,daemon=True).start()
    except Exception as e:
      messagebox.showerror("ERROR",f"错误:{e}")
  xc = threading.Thread(target=server,daemon=True)
  xc.start()
s()
def connt():
  global client_sock,is_connected
  target_ip = en.get()
  tg_port = en1.get()
  if is_connected:
    messagebox.showinfo("提示","当前已建立连接，无需重复连接")
    return
  if not target_ip.strip():
    messagebox.showerror("ERROR","请输入对方IP")
  else:
    if not tg_port.strip():
      messagebox.showerror("ERROR","请输入对方端口")
    else:
      try:
        target_port = int(tg_port)
      except ValueError:
        messagebox.showerror("ERROR","端口必须为纯数字")
        return
      try:
        client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_sock.connect((target_ip, target_port))
        is_connected = True
        client_sock.send("你好呀!".encode("utf-8"))
        def client_recv_task():
          global client_sock,is_connected
          while True:
            try:
              data = client_sock.recv(1024)
              if not data:
                break
              recv_msg = data.decode("utf-8")
              add.set(f"对方:{recv_msg}\n")
              root.after(0,work1)
            except:
              break
          is_connected = False
          client_sock = None
          add.set("[系统] 与对方连接断开\n")
          root.after(0,work1)
        threading.Thread(target=client_recv_task,daemon=True).start()
      except Exception as e:
        messagebox.showerror("ERROR",f"错误:{e}")
def send_msg():
  global client_sock,is_connected
  send_text = en2.get()
  if not send_text.strip():
    messagebox.showerror("ERROR","内容不能为空")
  else:
    if not is_connected or client_sock is None:
      messagebox.showerror("ERROR","尚未连接服务器，无法发送消息")
      return
    try:
      client_sock.send(send_text.encode("utf-8"))
      q.set("you:" + send_text + "\n")
      root.after(0,work2)
      en2.delete(0,"end")
      def scroll_end():
        tb.configure(state="normal")
        tb.see("end")
        tb.configure(state="disabled")
      root.after(0,scroll_end)
    except Exception as e:
      messagebox.showerror("ERROR",f"错误:{e}")
en = ctk.CTkEntry(master=root,width=560,font=("Cascadia Mono",15),placeholder_text="请输入对方IP...")
en.place(relx=0.01,rely=0.01)
la = ctk.CTkLabel(master=root,text=f"你的端口:{po}",font=("微软雅黑",15))
la.place(relx=0.83,rely=0.01)
en1 = ctk.CTkEntry(master=root,width=560,font=("Cascadia Mono",15),placeholder_text="请输入对方端口...")
en1.place(relx=0.01,rely=0.08)
bu = ctk.CTkButton(master=root,command=connt,text="连接",font=("微软雅黑",15),width=110)
bu.place(relx=0.83,rely=0.08)
tb = ctk.CTkTextbox(master=root,state="disabled",width=682,font=("微软雅黑",16),height=370)
tb.place(relx=0.01,rely=0.15)
en2 = ctk.CTkEntry(master=root,width=560,font=("微软雅黑",15),placeholder_text="请输入文本...")
en2.place(relx=0.01,rely=0.92)
bu1 = ctk.CTkButton(master=root,command=send_msg,text="发送",font=("微软雅黑",15),width=110)
bu1.place(relx=0.83,rely=0.92)

en2.bind("<Return>",lambda e:send_msg())
root.mainloop()
