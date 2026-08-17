import customtkinter as ctk
import requests
import threading
from tkinter import StringVar,messagebox

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")
root = ctk.CTk()
root.geometry("700x490")
root.title("[aaaTools:CTk]DeepSeek")
root.resizable(False,False)
hd = StringVar()
model = StringVar()
model.set("deepseek-v4-flash")
def q():
  tb.configure(state="normal")
  tb.insert("end",f"You:{en2.get()}\n\n\n")
  tb.configure(state="disabled")
def word():
  tb.configure(state="normal")
  tb.insert("end",hd.get())
  tb.configure(state="disabled")
  en2.delete(0,"end")
def change(mod):
  model.set(mod)
def chat():
  def cchat():
    key = en.get()
    question = en2.get()
    if not key.strip():
      messagebox.showerror("ERROR","Please enter your API Key")
    else:
      if not question.strip():
        messagebox.showerror("ERROR","Please enter text")
      else:
        try:
          root.after(0,q)
          url = "https://api.deepseek.com/v1/chat/completions"
      
          headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {key}"
          }
          payload = {
            "model": model.get(),
            "messages": [{"role": "user", "content": question}],
            "max_tokens": 5000
          }

          resp = requests.post(url, headers=headers, json=payload,timeout=15)
          res = resp.json()
          ans = res["choices"][0]["message"]["content"]
          hd.set(f"DeepSeek:{ans}\n\n\n")
          root.after(0,word)
        except Exception as e:
          messagebox.showerror("ERROR",f"error:{e}")
  st = threading.Thread(target=cchat)
  st.start()

en = ctk.CTkEntry(master=root,width=510,font=("Cascadia Mono",15),show="*",placeholder_text="Please enter your API Key...")
en.place(relx=0.01,rely=0.01)
om = ctk.CTkOptionMenu(master=root,font=("Cascadia Mono",12),command=change,values=["deepseek-v4-flash","deepseek-v4-pro","deepseek-coder"],)
om.place(relx=0.75,rely=0.01)

tb = ctk.CTkTextbox(master=root,state="disabled",width=682,font=("微软雅黑",16),height=390)
tb.place(relx=0.01,rely=0.1)

en2 = ctk.CTkEntry(master=root,width=560,font=("微软雅黑",15),placeholder_text="Please enter text...")
en2.place(relx=0.01,rely=0.92)
bu = ctk.CTkButton(master=root,command=chat,text="发送",width=110,font=("微软雅黑",15))
bu.place(relx=0.83,rely=0.92)

en2.bind("<Return>",lambda e:chat())
root.mainloop()
