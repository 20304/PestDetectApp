#!/usr/bin/env python3
"""
作物病虫害识别 - 独立 Python 版本
可在电脑上运行，功能与 Android App 相同
"""

import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os
import random

class PestDetectApp:
    def __init__(self, root):
        self.root = root
        self.root.title("作物病虫害识别")
        self.root.geometry("500x700")
        
        # 支持的作物
        self.crops = {
            "番茄": ["晚疫病", "灰霉病", "病毒病", "白粉虱"],
            "黄瓜": ["霜霉病", "白粉病", "靶斑病", "蓟马"],
            "莴笋": ["炭疽病", "菌核病", "病毒病", "软腐病"],
            "半夏": ["根腐病", "疫病", "褐斑病", "线虫"],
            "辣椒": ["病毒病", "疮痂病", "灰霉病", "疫病"],
            "川穹": ["白粉病", "根腐病", "叶枯病", "红白蜘蛛"],
            "砀山酥梨": ["锈病", "黑星病", "轮纹病"]
        }
        
        self.setup_ui()
    
    def setup_ui(self):
        # 标题
        title = tk.Label(self.root, text="作物病虫害识别", font=("Arial", 20, "bold"))
        title.pack(pady=10)
        
        # 图片显示区域
        self.image_label = tk.Label(self.root, text="点击选择图片", 
                                   width=50, height=20, relief="solid")
        self.image_label.pack(pady=10)
        self.image_label.bind("<Button-1>", self.select_image)
        
        # 按钮
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="选择图片", command=self.select_image,
                 width=15).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="模拟识别", command=self.simulate_detection,
                 width=15).pack(side=tk.LEFT, padx=5)
        
        # 结果区域
        self.result_text = tk.Text(self.root, height=10, width=50)
        self.result_text.pack(pady=10)
        
        # 支持的作物列表
        crops_text = "支持的作物:\n" + "\n".join([f"• {crop}" for crop in self.crops.keys()])
        tk.Label(self.root, text=crops_text, justify=tk.LEFT).pack(pady=5)
    
    def select_image(self, event=None):
        file_path = filedialog.askopenfilename(
            title="选择作物图片",
            filetypes=[("图片文件", "*.png *.jpg *.jpeg *.bmp")]
        )
        if file_path:
            try:
                img = Image.open(file_path)
                img.thumbnail((300, 300))
                photo = ImageTk.PhotoImage(img)
                self.image_label.config(image=photo)
                self.image_label.image = photo
                self.current_image = file_path
            except Exception as e:
                messagebox.showerror("错误", f"无法加载图片: {e}")
    
    def simulate_detection(self):
        if not hasattr(self, 'current_image'):
            messagebox.showwarning("提示", "请先选择图片")
            return
        
        crop = random.choice(list(self.crops.keys()))
        pest = random.choice(self.crops[crop])
        confidence = random.randint(70, 95)
        
        result = f"""识别结果：
🌱 作物：{crop}
🦠 病虫害：{pest}
📊 置信度：{confidence}%

防治建议：
1. 及时清除病株
2. 使用对应农药防治
3. 加强田间管理"""
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, result)
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    root = tk.tk()
    app = PestDetectApp(root)
    app.run()
