# 🔐 Encrypted Chat (Learning Project)

A **Python terminal chat app** built to explore **cybersecurity fundamentals**, including **encryption, key exchange, and secure communication**.

This project demonstrates how two peers can securely exchange messages over a network using **RSA public-key cryptography** — without relying on any external servers or libraries beyond Python’s standard networking tools and the `rsa` package.

> ⚠️ **Educational Purpose Only:**  
> This project is for **learning** and **experimentation**. It is **not** secure enough for real-world use, since RSA-1024 and direct encryption of messages have practical limitations.

---
Here is a demonstration on the chat working, on the left is my personal computer on the right is my home lab server:

<img width="1893" height="351" alt="chat" src="https://github.com/user-attachments/assets/5b409602-cdeb-4f1d-baa7-350471cce958" />


## 🧠 Learning Objectives

This project was created to help you:

- Understand how **TCP sockets** work in Python (`socket` and `threading`)
- Learn how **public/private key pairs** are generated and exchanged
- Explore **encryption and decryption** of messages using RSA
- Handle **bidirectional communication** securely
- Experiment with **basic secure protocols** and **message framing**
- See how identity and message authenticity could be added later (via signatures or hybrid crypto)

---

## ⚙️ Features

✅ Peer-to-peer encrypted communication (no central server)  
✅ RSA key exchange (public keys exchanged automatically)  
✅ Encrypted text messages  
✅ Custom username shown in prompt  
✅ Simple terminal interface  
✅ Works on local network or localhost  

---

## 🧩 How It Works

1. Each user generates an RSA public/private key pair when running the script.
2. The **host** waits for a connection; the **client** connects using the given IP and port.
3. They **exchange public keys** securely over the connection.
4. Each side then **encrypts messages** with the partner’s public key and **decrypts** incoming messages with their own private key.
5. The chat interface shows your name while typing and the partner’s name when messages arrive.

---

## 🚀 Getting Started

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Run as Host
In one terminal, start the host:

```bash
python3 chat.py --host --bind-ip 0.0.0.0 --port 2424 -n "Alice"
```

### 3️⃣ Run as Client
In another terminal (or another machine on the same network):

```bash
python3 chat.py --connect --peer-ip 127.0.0.0 --port 2424 -n "Bob"
```

#### For more information use --help 
<img width="815" height="424" alt="help" src="https://github.com/user-attachments/assets/774c577e-ceb2-4da8-ba3f-5b020bdee2f6" />


Now you have an encrypted chat between Alice and Bob 🕵️‍♂️


## 🧑‍💻 Author & Purpose

This project was created as part of a personal cybersecurity learning journey — to demystify encryption, understand communication protocols, and practice building secure tools from scratch.
