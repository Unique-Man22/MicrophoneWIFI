import socket
import pyaudio
import threading

# 音频参数
SAMPLE_RATE = 44100
CHANNELS = 1
FORMAT = pyaudio.paInt16
CHUNK = 1024


# UDP 接收
def udp_receiver():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(('0.0.0.0', 8888))

    p = pyaudio.PyAudio()
    stream = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=SAMPLE_RATE,
                    output=True,
                    frames_per_buffer=CHUNK)

    print("等待音频数据...")
    while True:
        data, addr = sock.recvfrom(4096)
        stream.write(data)
        print(f"收到 {len(data)} 字节来自 {addr}")


if __name__ == "__main__":
    udp_receiver()