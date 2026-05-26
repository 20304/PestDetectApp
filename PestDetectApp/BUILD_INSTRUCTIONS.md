# 作物病虫害识别 App - 构建指南

## 项目文件
- 项目目录: C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\894B4351F75C2FF53D358336BF5BF4D6\workspace\conv_19e5d0ddb07_835f2606cb8d\output\PestDetectApp
- 压缩包: PestDetectApp.zip (19.5 KB)

## 方案一：在线构建 APK（推荐）

### 1. Newly APK Builder（最简单）
1. 访问 https://natively.dev/apk-builder
2. 点击 'Drop your Android project ZIP here'
3. 上传 PestDetectApp.zip
4. 设置 Bundle Identifier: com.example.pestdetect
5. 点击 Build，等待 5-10 分钟
6. 下载生成的 APK 文件

### 2. Appetize.io
1. 访问 https://appetize.io/upload
2. 上传项目 ZIP 文件
3. 选择 Android 平台
4. 等待构建完成
5. 下载 APK

### 3. GitHub Actions（最稳定）
1. 创建 GitHub 仓库
2. 上传项目文件
3. 启用 Actions
4. 等待构建完成
5. 从 Actions 页面下载 APK

## 方案二：本地 Python 版本（无需安装）

### 运行步骤：
1. 安装依赖：
   ```
   pip install pillow
   ```

2. 运行程序：
   ```
   python pest_detect_standalone.py
   ```

   或双击 `run_pest_detect.bat`

### 功能：
- 选择图片文件
- 模拟病虫害识别
- 显示防治建议
- 支持 7 种作物

## 方案三：本地 Android Studio 构建

### 要求：
- Android Studio 2022+
- JDK 17
- Android SDK 34

### 步骤：
1. 用 Android Studio 打开项目
2. Build → Build Bundle(s) / APK(s)
3. 选择 Build APK(s)
4. 等待构建完成
5. APK 位置：app/build/outputs/apk/debug/

## 项目结构
```
PestDetectApp/
├── app/                    # Android 应用模块
├── scripts/               # 模型训练脚本
├── pest_detect_standalone.py  # Python 独立版
└── BUILD_INSTRUCTIONS.md  # 本文件
```

## 数据来源
基于 `E:\病虫害图像搜集` 目录：
- 7 种作物，79 个病虫害类别
- 289 张训练图片
- 按作物分类组织

## 技术支持
如需帮助，请提供：
1. 构建过程中出现的错误信息
2. 使用的构建方案
3. 设备/系统信息
