#!/usr/bin/env python3
"""
推理脚本 - 用于测试模型效果
"""

import cv2
import numpy as np
import pickle
import os
import json

class PestDetector:
    def __init__(self, model_dir="models"):
        """初始化检测器"""
        self.model_dir = model_dir
        
        # 加载作物分类器
        crop_model_path = os.path.join(model_dir, "crop_classifier.pkl")
        with open(crop_model_path, 'rb') as f:
            crop_data = pickle.load(f)
            self.crop_model = crop_data['model']
            self.crop_le = crop_data['label_encoder']
            self.crop_list = crop_data['crop_list']
        
        # 加载病虫害模型索引
        index_path = os.path.join(model_dir, "model_index.json")
        with open(index_path, 'r', encoding='utf-8') as f:
            self.model_index = json.load(f)
        
        # 预加载病虫害模型
        self.pest_models = {}
        for crop, model_path in self.model_index['pest_models'].items():
            try:
                with open(model_path, 'rb') as f:
                    self.pest_models[crop] = pickle.load(f)
                print(f"加载 {crop} 病虫害模型成功")
            except:
                print(f"加载 {crop} 病虫害模型失败")
        
        # HOG 参数
        self.hog = cv2.HOGDescriptor(_winSize=(128, 128),
                                    _blockSize=(16, 16),
                                    _blockStride=(8, 8),
                                    _cellSize=(8, 8),
                                    _nbins=9)
    
    def extract_features(self, img):
        """提取 HOG 特征"""
        # 调整尺寸
        img = cv2.resize(img, (128, 128))
        # 转为灰度
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        # 计算 HOG
        features = self.hog.compute(gray)
        return features.flatten()
    
    def predict_crop(self, img):
        """预测作物种类"""
        features = self.extract_features(img).reshape(1, -1)
        proba = self.crop_model.predict_proba(features)[0]
        
        # 获取前3个预测结果
        top3_idx = np.argsort(proba)[-3:][::-1]
        results = []
        for idx in top3_idx:
            crop_name = self.crop_le.inverse_transform([idx])[0]
            confidence = proba[idx]
            results.append({
                'crop': crop_name,
                'confidence': float(confidence)
            })
        
        return results
    
    def predict_pest(self, img, crop_name):
        """预测病虫害"""
        if crop_name not in self.pest_models:
            return None
        
        features = self.extract_features(img).reshape(1, -1)
        model_data = self.pest_models[crop_name]
        model = model_data['model']
        le = model_data['label_encoder']
        
        proba = model.predict_proba(features)[0]
        
        # 获取前3个预测结果
        top3_idx = np.argsort(proba)[-3:][::-1]
        results = []
        for idx in top3_idx:
            pest_name = le.inverse_transform([idx])[0]
            confidence = proba[idx]
            results.append({
                'pest': pest_name,
                'confidence': float(confidence)
            })
        
        return results
    
    def predict(self, img_path):
        """完整预测流程"""
        # 读取图片
        img = cv2.imread(img_path)
        if img is None:
            return {"error": "无法读取图片"}
        
        # 预测作物
        crop_results = self.predict_crop(img)
        primary_crop = crop_results[0]['crop']
        
        # 预测病虫害
        pest_results = self.predict_pest(img, primary_crop)
        
        return {
            'image': img_path,
            'crop_predictions': crop_results,
            'primary_crop': primary_crop,
            'pest_predictions': pest_results if pest_results else "该作物暂无病虫害模型"
        }

def test_with_sample_images():
    """用测试图片验证模型"""
    detector = PestDetector()
    
    # 测试图片（从数据集中随机选）
    test_images = [
        r"E:\病虫害图像搜集\番茄\病害\晚疫病\番茄晚疫病1.png",
        r"E:\病虫害图像搜集\黄瓜\霜霉病\黄瓜霜霉病1.png",
        r"E:\病虫害图像搜集\莴笋\炭疽病\莴笋炭疽病1.png"
    ]
    
    for img_path in test_images:
        if os.path.exists(img_path):
            print(f"\n测试图片: {img_path}")
            result = detector.predict(img_path)
            print(f"作物预测: {result['crop_predictions'][0]}")
            if result['pest_predictions']:
                print(f"病虫害预测: {result['pest_predictions'][0]}")
        else:
            print(f"图片不存在: {img_path}")

if __name__ == "__main__":
    print("=== 作物病虫害识别模型测试 ===")
    print("1. 初始化检测器...")
    detector = PestDetector()
    print(f"支持的作物: {detector.crop_list}")
    
    print("\n2. 测试推理...")
    test_with_sample_images()