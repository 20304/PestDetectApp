#!/usr/bin/env python3
"""
训练作物病虫害识别模型
使用 HOG + SVM 传统机器学习方法
"""

import os
import cv2
import numpy as np
import pickle
import joblib
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report
import matplotlib.pyplot as plt

# 配置
BASE_DIR = r"E:\病虫害图像搜集"
OUTPUT_DIR = "./models"
IMG_SIZE = (128, 128)  # 统一尺寸

def extract_hog_features(img):
    """提取 HOG 特征"""
    # 转为灰度
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # 计算 HOG 特征
    hog = cv2.HOGDescriptor(_winSize=(128, 128),
                           _blockSize=(16, 16),
                           _blockStride=(8, 8),
                           _cellSize=(8, 8),
                           _nbins=9)
    features = hog.compute(gray)
    return features.flatten()

def load_images_from_dir(root_dir, label):
    """从目录加载图片并提取特征"""
    features = []
    labels = []
    count = 0
    
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
                img_path = os.path.join(root, file)
                try:
                    # 读取图片
                    img = cv2.imread(img_path)
                    if img is None:
                        continue
                    
                    # 调整尺寸
                    img = cv2.resize(img, IMG_SIZE)
                    
                    # 提取特征
                    feat = extract_hog_features(img)
                    features.append(feat)
                    labels.append(label)
                    count += 1
                    
                except Exception as e:
                    print(f"处理失败 {img_path}: {e}")
    
    print(f"  {label}: {count} 张")
    return features, labels

def train_crop_classifier():
    """训练作物分类器（第一级）"""
    print("=== 训练作物分类器 ===")
    
    # 获取所有作物目录
    crops = []
    for item in os.listdir(BASE_DIR):
        if os.path.isdir(os.path.join(BASE_DIR, item)):
            # 统计图片数量
            count = 0
            for root, dirs, files in os.walk(os.path.join(BASE_DIR, item)):
                count += sum(1 for f in files if f.lower().endswith(('.png', '.jpg', '.jpeg')))
            if count >= 5:  # 至少5张图片
                crops.append(item)
    
    print(f"可用作物: {crops}")
    
    # 收集数据
    all_features = []
    all_labels = []
    
    for crop in crops:
        crop_dir = os.path.join(BASE_DIR, crop)
        features, labels = load_images_from_dir(crop_dir, crop)
        all_features.extend(features)
        all_labels.extend(labels)
    
    # 转换为 numpy 数组
    X = np.array(all_features)
    y = np.array(all_labels)
    
    print(f"\n总数据: {X.shape[0]} 张图片")
    print(f"特征维度: {X.shape[1]}")
    
    # 编码标签
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    # 划分训练测试集
    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
    )
    
    print(f"训练集: {X_train.shape[0]}, 测试集: {X_test.shape[0]}")
    
    # 训练 SVM
    print("\n训练 SVM 模型...")
    svm = SVC(kernel='linear', probability=True, random_state=42)
    svm.fit(X_train, y_train)
    
    # 评估
    train_acc = svm.score(X_train, y_train)
    test_acc = svm.score(X_test, y_test)
    print(f"训练准确率: {train_acc:.3f}")
    print(f"测试准确率: {test_acc:.3f}")
    
    # 保存模型
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    model_path = os.path.join(OUTPUT_DIR, "crop_classifier.pkl")
    with open(model_path, 'wb') as f:
        pickle.dump({
            'model': svm,
            'label_encoder': le,
            'crop_list': crops,
            'feature_dim': X.shape[1]
        }, f)
    
    print(f"\n模型已保存: {model_path}")
    return crops, le, svm

def train_pest_classifier(crop_name):
    """训练特定作物的病虫害分类器（第二级）"""
    print(f"\n=== 训练 {crop_name} 病虫害分类器 ===")
    
    crop_dir = os.path.join(BASE_DIR, crop_name)
    
    # 收集所有病虫害子目录
    pest_dirs = []
    for root, dirs, files in os.walk(crop_dir):
        # 只取直接子目录
        if root == crop_dir:
            for d in dirs:
                pest_path = os.path.join(root, d)
                # 检查是否有图片
                has_images = False
                for f in os.listdir(pest_path):
                    if f.lower().endswith(('.png', '.jpg', '.jpeg')):
                        has_images = True
                        break
                if has_images:
                    pest_dirs.append((d, pest_path))
    
    print(f"病虫害类别: {[d[0] for d in pest_dirs]}")
    
    if len(pest_dirs) < 2:
        print(f"  {crop_name} 的病虫害类别不足2个，跳过训练")
        return None
    
    # 收集数据
    all_features = []
    all_labels = []
    
    for pest_name, pest_dir in pest_dirs:
        features, labels = load_images_from_dir(pest_dir, pest_name)
        all_features.extend(features)
        all_labels.extend(labels)
    
    if len(all_features) < 10:
        print(f"  {crop_name} 总图片数不足10张，跳过训练")
        return None
    
    X = np.array(all_features)
    y = np.array(all_labels)
    
    print(f"总数据: {X.shape[0]} 张图片")
    
    # 编码标签
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    # 划分数据集
    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
    )
    
    # 训练 SVM
    svm = SVC(kernel='linear', probability=True, random_state=42)
    svm.fit(X_train, y_train)
    
    # 评估
    train_acc = svm.score(X_train, y_train)
    test_acc = svm.score(X_test, y_test)
    print(f"训练准确率: {train_acc:.3f}")
    print(f"测试准确率: {test_acc:.3f}")
    
    # 保存模型
    model_path = os.path.join(OUTPUT_DIR, f"pest_{crop_name}.pkl")
    with open(model_path, 'wb') as f:
        pickle.dump({
            'model': svm,
            'label_encoder': le,
            'pest_list': le.classes_.tolist(),
            'feature_dim': X.shape[1]
        }, f)
    
    print(f"模型已保存: {model_path}")
    return model_path

def main():
    print("开始训练作物病虫害识别模型...")
    
    # 1. 训练作物分类器
    crops, crop_le, crop_svm = train_crop_classifier()
    
    # 2. 为每个作物训练病虫害分类器
    pest_models = {}
    for crop in crops:
        model_path = train_pest_classifier(crop)
        if model_path:
            pest_models[crop] = model_path
    
    # 3. 生成模型索引文件
    index = {
        'crop_model': 'models/crop_classifier.pkl',
        'pest_models': pest_models,
        'supported_crops': crops,
        'total_crops': len(crops),
        'total_pest_models': len(pest_models)
    }
    
    with open(os.path.join(OUTPUT_DIR, 'model_index.json'), 'w', encoding='utf-8') as f:
        import json
        json.dump(index, f, ensure_ascii=False, indent=2)
    
    print("\n=== 训练完成 ===")
    print(f"作物分类器: models/crop_classifier.pkl")
    print(f"病虫害分类器: {len(pest_models)} 个")
    print(f"模型索引: models/model_index.json")

if __name__ == "__main__":
    main()