import socket
import threading
import argparse
import rsa
import sys
from ascii_art import ascii_art_welcome

PUBLIC_KEY, PRIVATE_KEY = rsa.newkeys(2048)


def _recv_decrypt(sock: socket.socket) -> str:
    data = sock.recv(4096)
    if not data:
        raise ConnectionError("peer disconnected during recv")
    return rsa.decrypt(data, PRIVATE_KEY).decode("utf-8", errors="replace")


def _encrypt_send(sock: socket.socket, partner_key: rsa.PublicKey, text: str) -> None:
    payload = rsa.encrypt(text.encode("utf-8"), partner_key)
    sock.sendall(payload)


def make_connections(
    bind_ip: str,
    peer_ip: str,
    port: int,
    host: bool,
    connect: bool,
    my_name: str,
):
    if host == connect:
        print("Choose exactly one: --host OR --connect")
        sys.exit(2)

    if host:
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((bind_ip, port))
        server.listen(1)
        print(f"[host] listening on {bind_ip}:{port} ...")
        client, addr = server.accept()
        print(f"[host] peer connected from {addr}")

        client.sendall(PUBLIC_KEY.save_pkcs1("PEM"))
        partner_pem = client.recv(4096)
        partner_key = rsa.PublicKey.load_pkcs1(partner_pem)

        partner_name = _recv_decrypt(client)
        _encrypt_send(client, partner_key, my_name)

        server.close()
        return client, partner_key, partner_name

    if connect:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        print(f"[connect] connecting to {peer_ip}:{port} ...")
        client.connect((peer_ip, port))

        partner_pem = client.recv(4096)
        partner_key = rsa.PublicKey.load_pkcs1(partner_pem)
        client.sendall(PUBLIC_KEY.save_pkcs1("PEM"))
        print("[connect] connected")

        _encrypt_send(client, partner_key, my_name)
        partner_name = _recv_decrypt(client)

        return client, partner_key, partner_name

    raise RuntimeError("unreachable")


def sending_messages(sock: socket.socket, partner_key: rsa.PublicKey, my_name: str):
    """Input loop showing your name as the prompt"""
    try:
        while True:
            try:
                message = input(f"{my_name} > ")
            except EOFError:
                break
            if not message:
                continue
            try:
                payload = rsa.encrypt(message.encode("utf-8"), partner_key)
            except ValueError as e:
                print(f"[error] message too long for RSA-1024 ({e}).")
                continue
            sock.sendall(payload)
    except (BrokenPipeError, ConnectionResetError):
        print("\n[info] connection closed (send)")
    finally:
        try:
            sock.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        sock.close()


def receiving_messages(sock: socket.socket, partner_name: str):
    """Receive encrypted messages and print them with partner name"""
    try:
        while True:
            data = sock.recv(4096)
            if not data:
                print("\n[info] peer disconnected")
                break
            try:
                plaintext = rsa.decrypt(data, PRIVATE_KEY).decode(
                    "utf-8", errors="replace"
                )
            except Exception as e:
                print(f"\n[warn] failed to decrypt message: {e}")
                continue
            print(f"\r{partner_name} > {plaintext}")
            print(f"{' ' * (len(partner_name) + 3)}\r", end="")
            print(f"{my_name} > ", end="", flush=True)
    except (ConnectionResetError, OSError):
        print("\n[info] connection closed (recv)")
    finally:
        try:
            sock.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        sock.close()


def parse_args():
    p = argparse.ArgumentParser(
        description="Encrypted chat (demo) with RSA key exchange"
    )
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "-r", "--host", action="store_true", help="Host an encrypted chat"
    )
    mode.add_argument(
        "-c", "--connect", action="store_true", help="Connect to an encrypted chat"
    )
    p.add_argument(
        "-n", "--name", type=str, default="user", help="Your display name in the chat"
    )
    p.add_argument("--bind-ip", default="0.0.0.0", help="IP to bind when hosting")
    p.add_argument(
        "--peer-ip",
        default="127.0.0.1",
        help="Peer IP to connect to when using --connect",
    )
    p.add_argument("--port", type=int, default=9999, help="TCP port (default: 9999)")
    return p.parse_args()


def main():
    ascii_art_welcome()
    args = parse_args()
    sock, partner_key, partner_name = make_connections(
        bind_ip=args.bind_ip,
        peer_ip=args.peer_ip,
        port=args.port,
        host=args.host,
        connect=args.connect,
        my_name=args.name,
    )

    global my_name
    my_name = args.name

    t_send = threading.Thread(
        target=sending_messages, args=(sock, partner_key, args.name), daemon=True
    )
    t_recv = threading.Thread(
        target=receiving_messages, args=(sock, partner_name), daemon=True
    )
    t_recv.start()
    t_send.start()

    try:
        t_recv.join()
    except KeyboardInterrupt:
        print("\n[info] Ctrl+C - exiting")


if __name__ == "__main__":
    main()
