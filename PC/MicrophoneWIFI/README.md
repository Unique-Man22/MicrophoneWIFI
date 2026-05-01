# 无线麦克风 - 手机变电脑麦克风工具

## 项目简介
本项目是一款将Android手机转化为电脑无线麦克风的开源工具，通过局域网UDP协议实现音频实时传输。解决了有线麦克风的束缚问题，让用户可以利用手机麦克风轻松实现电脑音频输入，适用于会议、直播、语音输入等多种场景。核心优势包括低延迟传输、极简操作界面、虚拟麦克风支持和跨应用兼容。

## 功能特性
### 手机端
- ✅ 实时音频采集与低延迟UDP传输
- ✅ 前台服务运行，防止后台被系统杀死
- ✅ 动态权限申请，使用更安全
- ✅ 极简UI界面，操作直观
- ✅ 支持Android 8.0及以上版本

### 电脑端
- ✅ 实时接收手机音频数据并播放
- ✅ 低延迟处理（44100Hz单声道PCM 16bit）
- ✅ 图形化界面，操作简单
- ✅ 支持选择多种音频输出设备
- ✅ 自动显示电脑IP地址，方便手机连接
- ✅ 端口占用检测与友好提示
- ✅ 支持VB-Cable虚拟麦克风，兼容各类应用

## 环境依赖
### 电脑端
- 操作系统：Windows/macOS/Linux
- Python版本：3.7及以上
- 依赖库：pyaudio
- 可选依赖：VB-Cable虚拟麦克风（推荐）

### 手机端
- 操作系统：Android 8.0及以上
- 权限要求：麦克风权限、网络权限
- 网络要求：与电脑处于同一局域网

## 安装部署
### 1. 克隆仓库
```bash
# 克隆项目到本地
 git clone https://github.com/Unique-Man22/MicrophoneWIFI.git
 cd MicrophoneWIFI/PC/MicrophoneWIFI
```

### 2. 安装Python环境
从[Python官网](https://www.python.org/downloads/)下载并安装Python 3.7+，安装时请勾选"Add Python to PATH"选项。

### 3. 安装依赖库
```bash
# 安装pyaudio
 pip install pyaudio
```

**如果安装pyaudio失败，请尝试以下方法：**
```bash
# 方法1：使用pipwin（Windows系统）
 pip install pipwin
 pipwin install pyaudio

# 方法2：手动下载wheel包
# 访问https://github.com/spatialaudio/portaudio-binaries下载对应版本
 pip install 下载的wheel包路径
```

### 4. 安装虚拟麦克风（可选但推荐）
虚拟麦克风可让微信、Zoom、OBS等应用直接使用手机麦克风：
1. 访问[VB-Audio Virtual Cable](https://vb-audio.com/Cable/)下载并安装
2. 安装完成后系统会出现"CABLE Input"和"CABLE Output"设备

## 使用教程
### 电脑端操作
1. **启动接收程序**
```bash
 python mic_receiver.py
```

2. **配置连接**
- 程序启动后会自动显示电脑IP地址和监听端口
- 在界面中选择音频输出设备（推荐选择"CABLE Input"）

3. **开始监听**
- 点击"▶ 启动监听"按钮
- 状态显示为"正在监听 [电脑IP]:8888，等待手机连接..."

### 手机端操作
1. 确保手机与电脑处于同一局域网
2. 打开Android应用，授予麦克风权限
3. 输入电脑IP地址
4. 点击"开始采集与传输"按钮

### 虚拟麦克风使用
1. 电脑端选择"CABLE Input"作为输出设备
2. 在目标应用中选择"CABLE Output"作为输入设备（如微信、Zoom、OBS等）

## 目录结构
```
MicrophoneWIFI/
├── PC/
│   └── MicrophoneWIFI/
│       ├── mic_receiver.py   # 电脑端音频接收程序
│       ├── network_test.py   # 网络连接测试工具
│       ├── test.py           # 简单测试程序
│       └── README.md         # 使用说明
└── Android/
    └── app/
        ├── src/main/java/com/example/wirelessmic/
        │   ├── MainActivity.kt           # 主界面
        │   ├── AudioCaptureService.kt    # 前台服务
        │   ├── AudioCaptureThread.kt     # 音频采集线程
        │   └── UdpSenderThread.kt        # UDP发送线程
        └── src/main/res/
            ├── layout/activity_main.xml  # 主界面布局
            └── values/                   # 资源文件
```

## 常见问题FAQ
### Q1: 无法连接到手机怎么办？
**A:** 请检查：
1. 手机和电脑是否在同一局域网
2. 防火墙是否允许UDP 8888端口
3. 手机端输入的IP地址是否正确
4. 是否有其他程序占用8888端口

### Q2: 音频有延迟或卡顿如何解决？
**A:** 建议：
1. 使用5GHz WiFi或有线连接
2. 关闭其他占用网络的程序
3. 确保电脑性能充足

### Q3: 安装pyaudio失败怎么办？
**A:** 参考安装部署中的替代方法，使用pipwin或手动下载wheel包

### Q4: 没有声音输出怎么办？
**A:** 请检查：
1. 音频输出设备是否选择正确
2. 系统音量是否被静音
3. VB-Cable是否正确安装

## 许可证
本项目仅供学习和研究使用。如需商业使用，请联系作者获取授权。

## 免责声明
本项目为开源工具，使用时请遵守相关法律法规，不得用于非法用途。作者不对使用本工具产生的任何后果负责。