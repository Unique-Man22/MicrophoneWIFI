#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
手机麦克风音频接收器（简化版）
通过局域网 UDP 接收 Android 手机发送的实时 PCM 音频流并播放
"""

import socket
import pyaudio
import threading
import time
import sys

# ===================== 宏定义/常量配置 =====================
# 端口号常量，修改这里即可全局生效
UDP_PORT = 8888  # 可改为6666、9999等，需与手机端保持一致
# ==========================================================

class SimpleAudioReceiver:
    """简化版音频接收器"""

    def __init__(self, port=UDP_PORT):  # 使用常量作为默认值
        self.port = port
        self.running = False
        self.connected = False
        self.total_bytes = 0
        self.last_client = None

        # 音频参数（与手机端完全匹配）
        self.SAMPLE_RATE = 44100
        self.CHANNELS = 1
        self.FORMAT = pyaudio.paInt16
        self.CHUNK = 1024

        # 线程和套接字
        self.receive_thread = None
        self.sock = None
        self.pyaudio_instance = None
        self.stream = None

        # 获取本地IP地址
        self.local_ip = self.get_local_ip()

    def get_local_ip(self):
        """获取本地局域网IP地址"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
            return local_ip
        except Exception:
            try:
                hostname = socket.gethostname()
                local_ip = socket.gethostbyname(hostname)
                return local_ip
            except Exception:
                return "127.0.0.1"

    def list_audio_devices(self):
        """列出所有音频输出设备"""
        print("\n可用的音频输出设备:")
        print("-" * 50)
        p = pyaudio.PyAudio()
        devices = []
        for i in range(p.get_device_count()):
            info = p.get_device_info_by_index(i)
            if info['maxOutputChannels'] > 0:
                devices.append({
                    'index': i,
                    'name': info['name'],
                    'channels': info['maxOutputChannels']
                })
                print(f"  [{i}] {info['name']} (输出通道: {info['maxOutputChannels']})")
        p.terminate()
        return devices

    def start(self, device_index=None):
        """启动音频接收"""
        if self.running:
            print("接收器已经在运行中")
            return False

        try:
            # 创建 UDP 套接字
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

            # 尝试绑定端口
            try:
                self.sock.bind(('0.0.0.0', self.port))
            except socket.error as e:
                print(f"✗ 端口 {self.port} 被占用，请关闭其他程序")
                return False

            self.sock.settimeout(1.0)  # 设置超时以便能够停止

            # 初始化 PyAudio
            self.pyaudio_instance = pyaudio.PyAudio()

            # 打开音频输出流
            self.stream = self.pyaudio_instance.open(
                format=self.FORMAT,
                channels=self.CHANNELS,
                rate=self.SAMPLE_RATE,
                output=True,
                output_device_index=device_index,
                frames_per_buffer=self.CHUNK
            )

            self.running = True
            self.connected = False
            self.total_bytes = 0
            self.last_client = None

            # 启动接收线程
            self.receive_thread = threading.Thread(target=self._receive_loop, daemon=True)
            self.receive_thread.start()

            print(f"✓ 成功启动接收器")
            print(f"✓ 监听地址: {self.local_ip}:{self.port}")
            print(f"✓ 等待手机连接...")
            return True

        except Exception as e:
            print(f"✗ 启动失败: {str(e)}")
            self.stop()
            return False

    def stop(self):
        """停止音频接收"""
        if not self.running:
            return

        print("正在停止接收器...")
        self.running = False

        # 等待线程结束
        if self.receive_thread and self.receive_thread.is_alive():
            self.receive_thread.join(timeout=2.0)

        # 关闭流
        if self.stream:
            try:
                self.stream.stop_stream()
                self.stream.close()
            except:
                pass
            self.stream = None

        # 关闭 PyAudio
        if self.pyaudio_instance:
            try:
                self.pyaudio_instance.terminate()
            except:
                pass
            self.pyaudio_instance = None

        # 关闭套接字
        if self.sock:
            try:
                self.sock.close()
            except:
                pass
            self.sock = None

        self.connected = False
        print("✓ 接收器已停止")

    def _receive_loop(self):
        """接收数据的主循环"""
        while self.running:
            try:
                # 接收数据
                data, addr = self.sock.recvfrom(4096)

                if not self.connected:
                    self.connected = True
                    self.last_client = addr
                    print(f"✓ 已连接: {addr[0]}:{addr[1]}")

                self.total_bytes += len(data)

                # 写入音频流
                try:
                    self.stream.write(data)
                except Exception as e:
                    # 音频流写入错误
                    print(f"音频流写入错误: {e}")
                    break

            except socket.timeout:
                # 超时是正常的，继续循环
                if self.connected:
                    self.connected = False
                    print("连接断开，等待重新连接...")
                continue

            except Exception as e:
                if self.running:
                    print(f"接收错误: {str(e)}")
                break

    def get_status(self):
        """获取状态信息"""
        return {
            'running': self.running,
            'connected': self.connected,
            'total_bytes': self.total_bytes,
            'last_client': self.last_client,
            'local_ip': self.local_ip,
            'port': self.port
        }


def main():
    """主函数"""
    print("=" * 50)
    print("手机麦克风音频接收器（简化版）")
    print("=" * 50)

    # 创建接收器（默认使用常量端口，也可手动传参覆盖）
    receiver = SimpleAudioReceiver(port=UDP_PORT)

    # 显示网络信息
    print(f"\n网络信息:")
    print(f"本机IP: {receiver.local_ip}")
    print(f"监听端口: {receiver.port}")

    # 列出音频设备
    devices = receiver.list_audio_devices()

    # 选择音频设备
    device_index = None
    if devices:
        print("\n选择音频输出设备:")
        print("  1. 使用默认设备")
        print("  2. 选择特定设备")

        # 尝试自动选择 VB-Cable 设备
        vb_cable_found = False
        for d in devices:
            if 'CABLE' in d['name'].upper():
                device_index = d['index']
                print(f"✓ 自动选择 VB-Cable 设备: [{d['index']}] {d['name']}")
                vb_cable_found = True
                break

        if not vb_cable_found:
            print("✓ 使用默认音频设备")
    else:
        print("✗ 未找到音频输出设备")

    # 启动接收器
    print("\n" + "=" * 50)
    print("按 Ctrl+C 停止接收器")
    print("=" * 50)

    if not receiver.start(device_index):
        print("启动失败，程序退出")
        return

    try:
        # 显示状态信息
        start_time = time.time()
        last_bytes = 0
        last_update_time = time.time()

        print("\n状态信息:")
        print("-" * 50)

        while receiver.running:
            # 更新状态显示
            status = receiver.get_status()

            # 计算数据速率
            current_time = time.time()
            time_diff = current_time - last_update_time

            if time_diff >= 1.0:  # 每秒更新一次
                bytes_diff = status['total_bytes'] - last_bytes
                data_rate = bytes_diff / time_diff / 1024  # KB/s

                # 计算运行时间
                elapsed = current_time - start_time
                hours = int(elapsed // 3600)
                minutes = int((elapsed % 3600) // 60)
                seconds = int(elapsed % 60)

                # 清屏并显示状态
                sys.stdout.write("\033[2J\033[H")  # 清屏
                print("=" * 50)
                print("手机麦克风音频接收器（简化版）")
                print("=" * 50)
                print(f"\n网络信息:")
                print(f"本机IP: {status['local_ip']}:{status['port']}")

                if status['connected'] and status['last_client']:
                    print(f"手机IP: {status['last_client'][0]}:{status['last_client'][1]}")
                else:
                    print(f"手机IP: 未连接")

                print(f"\n状态: {'已连接' if status['connected'] else '等待连接'}")
                print(f"已接收数据: {status['total_bytes'] / 1024:.2f} KB")
                print(f"数据速率: {data_rate:.2f} KB/s")
                print(f"运行时间: {hours:02d}:{minutes:02d}:{seconds:02d}")
                print("\n按 Ctrl+C 停止")
                print("-" * 50)

                last_bytes = status['total_bytes']
                last_update_time = current_time

            time.sleep(0.1)  # 短暂休眠

    except KeyboardInterrupt:
        print("\n\n正在停止接收器...")
    finally:
        receiver.stop()
        print("\n程序已退出")


if __name__ == "__main__":
    main()