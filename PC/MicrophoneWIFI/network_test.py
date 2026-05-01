#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
网络连接测试工具
用于测试 UDP 端口是否正常工作
"""

import socket
import threading
import time


def test_udp_port(port=8888, timeout=30):
    """测试 UDP 端口是否可以接收数据"""
    print(f"开始测试 UDP 端口 {port}...")
    print(f"请在 {timeout} 秒内从手机发送数据到本机")
    print(f"本机IP地址: {get_local_ip()}")
    print("-" * 50)

    try:
        # 创建 UDP 套接字
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind(('0.0.0.0', port))
        sock.settimeout(1.0)

        print(f"✓ 成功绑定到端口 {port}")
        print("等待接收数据...")

        start_time = time.time()
        received_count = 0
        total_bytes = 0
        last_client = None

        while time.time() - start_time < timeout:
            try:
                data, addr = sock.recvfrom(4096)
                received_count += 1
                total_bytes += len(data)
                last_client = addr

                print(f"✓ 收到第 {received_count} 个数据包")
                print(f"  来源: {addr[0]}:{addr[1]}")
                print(f"  大小: {len(data)} 字节")
                print(f"  总计: {total_bytes} 字节")
                print("-" * 50)

            except Exception as e:
                if "timeout" not in str(e).lower():
                    print(f"错误: {e}")
                continue

        sock.close()

        print("\n测试结果:")
        print(f"✓ 测试完成")
        print(f"✓ 共收到 {received_count} 个数据包")
        print(f"✓ 总计 {total_bytes} 字节")
        if last_client:
            print(f"✓ 最后连接的设备: {last_client[0]}:{last_client[1]}")

        if received_count > 0:
            print("\n✓ UDP 端口工作正常！")
            print("✓ 手机可以成功发送数据到电脑")
        else:
            print("\n✗ 未收到任何数据")
            print("✗ 请检查:")
            print("  1. 手机和电脑是否在同一局域网")
            print("  2. 手机端是否输入了正确的电脑IP地址")
            print("  3. 防火墙是否阻止了 UDP 端口")
            print("  4. 手机端是否正在发送数据")

    except socket.error as e:
        print(f"\n✗ 端口绑定失败: {e}")
        print("✗ 可能原因:")
        print("  1. 端口被其他程序占用")
        print("  2. 防火墙阻止了端口绑定")
        print("\n解决方法:")
        print("  1. 关闭其他使用该端口的程序")
        print("  2. 临时关闭防火墙测试")
        print("  3. 使用其他端口")

    except Exception as e:
        print(f"\n✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()


def get_local_ip():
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


def check_firewall():
    """检查防火墙设置"""
    print("\n防火墙检查:")
    print("-" * 50)
    print("请确保 Windows 防火墙允许 Python 程序访问网络")
    print("\n配置方法:")
    print("1. 打开'Windows Defender 防火墙'")
    print("2. 点击'允许应用通过防火墙'")
    print("3. 找到 Python 或你的程序")
    print("4. 勾选'专用'和'公用'网络")
    print("\n或者添加 UDP 端口规则:")
    print("1. 打开'Windows Defender 防火墙高级设置'")
    print("2. 入站规则 → 新建规则")
    print("3. 选择'端口' → UDP → 特定本地端口: 8888")
    print("4. 选择'允许连接'")
    print("5. 勾选'域'、'专用'、'公用'")
    print("6. 命名规则: 'UDP 8888'")


def main():
    """主函数"""
    print("=" * 50)
    print("UDP 网络连接测试工具")
    print("=" * 50)

    # 显示网络信息
    print("\n网络信息:")
    print(f"本机IP: {get_local_ip()}")
    print(f"测试端口: 8888")

    # 检查防火墙
    check_firewall()

    # 开始测试
    print("\n" + "=" * 50)
    input("\n按 Enter 键开始测试...")
    print("=" * 50)

    test_udp_port(port=8888, timeout=30)


if __name__ == "__main__":
    main()
