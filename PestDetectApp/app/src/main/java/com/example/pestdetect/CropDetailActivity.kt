package com.example.pestdetect

import android.os.Bundle
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity

class CropDetailActivity : AppCompatActivity() {
    
    private lateinit var tvCropTitle: TextView
    private lateinit var tvDiseaseList: TextView
    
    private val diseaseDatabase = mapOf(
        "番茄" to """病害类：
  • 病毒病 • 猝倒病 • 灰霉病
  • 菌核病 • 枯萎病 • 溃疡病
  • 脐腐病 • 青枯病 • 晚疫病
  • 细菌性髓部坏死 • 叶霉病 • 早疫病
虫害类：
  • 白粉虱 • 地老虎 • 金针虫
  • 蝼蛄 • 棉铃虫 • 蛴螬
  • 潜叶蛾 • 线虫 • 蚜虫
  • 烟粉虱 • 烟青虫""",
        
        "黄瓜" to """病虫害：
  • 靶斑病 • 白粉病 • 白粉虱
  • 斑潜蝇 • 病毒病 • 根腐病
  • 瓜绢螟 • 灰霉病 • 蓟马
  • 螨虫 • 蔓枯病 • 霜霉病
  • 炭疽病 • 细菌性角斑病
  • 线虫 • 蚜虫 • 正常状态""",
        
        "莴笋" to """病虫害：
  • 病毒病 • 黑斑病 • 灰霉病
  • 菌核病 • 空心 • 青枯病
  • 软腐病 • 霜霉病 • 炭疽病
区别对比：
  • 病毒病vs肥害 • 菌核病vs霜冻
生理性病害：
  • 冻害 • 缺钙 • 缺铁""",
        
        "半夏" to """病虫害：
  • 根腐病 • 根螨 • 褐斑病
  • 褐斑穿孔病 • 软腐病
  • 线虫 • 疫病 • 紫斑病""",
        
        "辣椒" to """病虫害：
  • 病毒病 • 疮痂病 • 灰霉病
  • 枯萎病 • 轮纹病（早疫病）
  • 软腐病 • 炭疽 • 疫病""",
        
        "川穹" to """病虫害：
  • 白粉病 • 根腐病
  • 红白蜘蛛 • 叶枯病（含发病过程）""",
        
        "砀山酥梨" to """病虫害：
  • 锈病/黑星病/轮纹病等"""
    )
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_crop_detail)
        
        tvCropTitle = findViewById(R.id.tvCropTitle)
        tvDiseaseList = findViewById(R.id.tvDiseaseList)
        
        val cropName = intent.getStringExtra("crop_name") ?: "未知作物"
        tvCropTitle.text = "$cropName - 病虫害详情"
        
        val diseases = diseaseDatabase[cropName] ?: "暂无详细数据"
        tvDiseaseList.text = diseases
    }
}