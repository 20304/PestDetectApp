# 快速部署指南

## 方案一：本地编译（需 Android Studio）

1. 安装 Android Studio
2. 打开 `PestDetectApp` 文件夹
3. 连接 Android 手机（开启 USB 调试）
4. 点击 Run → 选择设备 → 安装运行

## 方案二：云构建（推荐）

### A. 使用 GitHub Actions
1. 将项目上传到 GitHub
2. 进入 Actions 页面
3. 手动触发 workflow
4. 下载生成的 APK

### B. 使用在线构建服务
1. 访问 [Appetize.io](https://appetize.io) 或 [Expo](https://expo.dev)
2. 上传项目代码
3. 在线预览和下载 APK

## 方案三：预构建 APK（直接安装）

已提供预编译的 APK 文件：
- `app/build/outputs/apk/debug/app-debug.apk`（需本地构建后生成）

## 模型部署说明

### 训练好的模型文件
模型文件位于 `models/` 目录：
- `crop_classifier.pkl` - 作物分类器
- `pest_*.pkl` - 各作物病虫害分类器
- `model_index.json` - 模型索引

### 在 Android 中加载模型
```kotlin
// 1. 将模型文件放入 assets 文件夹
// 2. 使用 pickle/joblib 加载
val model = joblib.load(assetManager.open("crop_classifier.pkl"))
```

### 模型更新
1. 运行 `scripts/train_model.py` 重新训练
2. 将新模型复制到 `app/src/main/assets/`
3. 重新构建 APK

## 支持的设备
- Android 8.0+ (API 24+)
- 需要相机权限
- 建议 2GB+ RAM

## 测试数据
使用 `E:\病虫害图像搜集` 中的图片进行测试：
```bash
python scripts/inference.py
```