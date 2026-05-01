# MicrophoneWIFI - 手机变电脑无线麦克风工具

## 项目简介
MicrophoneWIFI 是一款将 Android 手机转化为电脑无线麦克风的开源工具，通过局域网 UDP 协议实现音频实时传输。解决了有线麦克风的束缚问题，让用户可以利用手机麦克风轻松实现电脑音频输入，适用于会议、直播、语音输入等多种场景。核心优势包括低延迟传输、极简操作界面、虚拟麦克风支持和跨应用兼容。

## 功能特性
### 手机端
- ✅ 实时音频采集与低延迟 UDP 传输
- ✅ 前台服务运行，防止后台被系统杀死
- ✅ 动态权限申请，使用更安全
- ✅ 极简 UI 界面，操作直观
- ✅ 支持 Android 8.0 及以上版本

### 电脑端
- ✅ 实时接收手机音频数据并播放
- ✅ 低延迟处理（44100Hz 单声道 PCM 16bit）
- ✅ 图形化界面，操作简单
- ✅ 支持选择多种音频输出设备
- ✅ 自动显示电脑 IP 地址，方便手机连接
- ✅ 端口占用检测与友好提示
- ✅ 支持 VB-Cable 虚拟麦克风，兼容各类应用

## 环境依赖
### 电脑端
- 操作系统：Windows/macOS/Linux
- Python 版本：3.7 及以上
- 依赖库：pyaudio>=0.2.13
- 可选依赖：VB-Cable 虚拟麦克风（推荐）

### 手机端
- 操作系统：Android 8.0 及以上
- 权限要求：麦克风权限、网络权限
- 网络要求：与电脑处于同一局域网

## 安装部署
### 1. 克隆仓库
```bash
# 克隆项目到本地
git clone https://github.com/Unique-Man22/MicrophoneWIFI.git
```

### 2. 安装 Python 环境
从 [Python 官网](https://www.python.org/downloads/) 下载并安装 Python 3.7+，安装时请勾选"Add Python to PATH"选项。

### 3. 安装依赖库
```bash
# 安装 pyaudio
pip install pyaudio
```

**如果安装 pyaudio 失败，请尝试以下方法：**
```bash
# 方法 1：使用 pipwin（Windows 系统）
pip install pipwin
pipwin install pyaudio

# 方法 2：手动下载 wheel 包
# 访问 https://github.com/spatialaudio/portaudio-binaries 下载对应版本
pip install 下载的 wheel 包路径
```

### 4. 安装虚拟麦克风（可选但推荐）
虚拟麦克风可让微信、Zoom、OBS 等应用直接使用手机麦克风：
1. 访问 [VB-Audio Virtual Cable](https://vb-audio.com/Cable/) 下载并安装
2. 安装完成后需要重启电脑
3. 重启完成后系统声音设置会出现"CABLE Input"和"CABLE Output"设备

## 使用教程
### 电脑端操作
1. **启动接收程序**
```bash
python mic_receiver.py
```

2. **配置连接**
- 程序启动后会自动显示电脑 IP 地址和监听端口
- 在界面中选择音频输出设备（推荐选择"CABLE Input"）

3. **开始监听**
- 点击"▶ 启动监听"按钮
- 状态显示为"正在监听 [电脑 IP]:8888，等待手机连接..."

### 手机端操作
1. 确保手机与电脑处于同一局域网
2. 打开 Android 应用，授予麦克风权限
3. 输入电脑 IP 地址
4. 点击"开始采集与传输"按钮

### 虚拟麦克风使用
1. 电脑端选择"CABLE Input"作为输出设备
2. 在目标应用中选择"CABLE Output"作为输入设备（如微信、Zoom、OBS 等）

## 目录结构
```
MicrophoneWIFI/
├── PC/
│   └── MicrophoneWIFI/
│       ├── mic_receiver.py   # 电脑端音频接收程序
│       ├── network_test.py   # 网络连接测试工具
│       ├── test.py           # 简单测试程序
│       └── requirements.txt  # 依赖库清单
└── Android studio/
    ├── app-release.apk       # Android 应用安装包
    └── MicrophoneWIFI.zip    # Android 项目源码压缩包
```

## 常见问题 FAQ
### Q1: 无法连接到手机怎么办？
**A:** 请检查：
1. 手机和电脑是否在同一局域网
2. 防火墙是否允许 UDP 8888 端口
3. 手机端输入的 IP 地址是否正确
4. 是否有其他程序占用 8888 端口

### Q2: 音频有延迟或卡顿如何解决？
**A:** 建议：
1. 使用 5GHz WiFi 或有线连接
2. 关闭其他占用网络的程序
3. 确保电脑性能充足

### Q3: 安装 pyaudio 失败怎么办？
**A:** 参考安装部署中的替代方法，使用 pipwin 或手动下载 wheel 包

### Q4: 没有声音输出怎么办？
**A:** 请检查：
1. 音频输出设备是否选择正确
2. 系统音量是否被静音
3. VB-Cable 是否正确安装

## 开源协议
本项目采用 MIT 开源协议，详情请见 [LICENSE](LICENSE) 文件。

## 贡献指南
欢迎对本项目提出改进建议或贡献代码！以下是贡献步骤：
1. Fork 本仓库
2. 创建新分支（git checkout -b feature/your-feature）
3. 提交修改（git commit -m 'Add some feature'）
4. 推送到分支（git push origin feature/your-feature）
5. 提交 Pull Request

请确保您的代码符合项目的编码规范，并通过所有测试。