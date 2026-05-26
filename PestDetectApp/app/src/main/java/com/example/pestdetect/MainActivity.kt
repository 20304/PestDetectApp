package com.example.pestdetect

import android.Manifest
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.net.Uri
import android.os.Bundle
import android.provider.MediaStore
import android.widget.Button
import android.widget.ImageView
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import com.guolindev.permissionx.PermissionX
import java.io.File
import java.io.FileOutputStream

class MainActivity : AppCompatActivity() {
    
    private lateinit var btnCamera: Button
    private lateinit var btnGallery: Button
    private lateinit var imageView: ImageView
    private lateinit var tvResult: TextView
    private lateinit var tvCropList: TextView
    
    private val REQUEST_IMAGE_CAPTURE = 1
    private val REQUEST_PICK_IMAGE = 2
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        
        // 初始化视图
        btnCamera = findViewById(R.id.btnCamera)
        btnGallery = findViewById(R.id.btnGallery)
        imageView = findViewById(R.id.imageView)
        tvResult = findViewById(R.id.tvResult)
        tvCropList = findViewById(R.id.tvCropList)
        
        // 显示支持的作物列表
        showSupportedCrops()
        
        // 相机按钮点击
        btnCamera.setOnClickListener {
            requestCameraPermission()
        }
        
        // 相册按钮点击
        btnGallery.setOnClickListener {
            pickImageFromGallery()
        }
    }
    
    private fun showSupportedCrops() {
        val crops = listOf(
            "🍅 番茄 (86张图片)",
            "🥒 黄瓜 (67张图片)",
            "🥬 莴笋 (48张图片)",
            "🌿 半夏 (44张图片)",
            "🌶️ 辣椒 (21张图片)",
            "🌱 川穹 (17张图片)",
            "🍐 砀山酥梨 (6张图片)"
        )
        tvCropList.text = "支持的作物:\n" + crops.joinToString("\n")
    }
    
    private fun requestCameraPermission() {
        PermissionX.init(this)
            .permissions(Manifest.permission.CAMERA, Manifest.permission.WRITE_EXTERNAL_STORAGE)
            .request { allGranted, _, _ ->
                if (allGranted) {
                    openCamera()
                } else {
                    Toast.makeText(this, "需要相机和存储权限", Toast.LENGTH_SHORT).show()
                }
            }
    }
    
    private fun openCamera() {
        val intent = Intent(MediaStore.ACTION_IMAGE_CAPTURE)
        if (intent.resolveActivity(packageManager) != null) {
            startActivityForResult(intent, REQUEST_IMAGE_CAPTURE)
        } else {
            Toast.makeText(this, "没有可用的相机应用", Toast.LENGTH_SHORT).show()
        }
    }
    
    private fun pickImageFromGallery() {
        val intent = Intent(Intent.ACTION_PICK, MediaStore.Images.Media.EXTERNAL_CONTENT_URI)
        intent.type = "image/*"
        startActivityForResult(intent, REQUEST_PICK_IMAGE)
    }
    
    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        
        if (resultCode == RESULT_OK) {
            when (requestCode) {
                REQUEST_IMAGE_CAPTURE -> {
                    val imageBitmap = data?.extras?.get("data") as? Bitmap
                    imageBitmap?.let {
                        imageView.setImageBitmap(it)
                        processImage(it)
                    }
                }
                REQUEST_PICK_IMAGE -> {
                    val imageUri = data?.data
                    imageUri?.let {
                        val bitmap = MediaStore.Images.Media.getBitmap(contentResolver, it)
                        imageView.setImageBitmap(bitmap)
                        processImage(bitmap)
                    }
                }
            }
        }
    }
    
    private fun processImage(bitmap: Bitmap) {
        // 这里应该调用模型推理
        // 暂时模拟结果
        val mockResult = simulateDetection(bitmap)
        tvResult.text = mockResult
        
        // 保存图片到临时文件（用于后续模型推理）
        saveImageForInference(bitmap)
    }
    
    private fun simulateDetection(bitmap: Bitmap): String {
        // 模拟识别结果
        val crops = listOf("番茄", "黄瓜", "莴笋", "半夏", "辣椒", "川穹", "砀山酥梨")
        val pests = mapOf(
            "番茄" to listOf("晚疫病", "灰霉病", "病毒病", "白粉虱"),
            "黄瓜" to listOf("霜霉病", "白粉病", "靶斑病", "蓟马"),
            "莴笋" to listOf("炭疽病", "菌核病", "病毒病", "软腐病"),
            "半夏" to listOf("根腐病", "疫病", "褐斑病", "线虫"),
            "辣椒" to listOf("病毒病", "疮痂病", "灰霉病", "疫病"),
            "川穹" to listOf("白粉病", "根腐病", "叶枯病", "红白蜘蛛"),
            "砀山酥梨" to listOf("锈病", "黑星病", "轮纹病")
        )
        
        val randomCrop = crops.random()
        val randomPest = pests[randomCrop]?.random() ?: "未知病害"
        
        return """识别结果：
🌱 作物：$randomCrop
🦠 病虫害：$randomPest
📊 置信度：${String.format("%.1f", 70 + Math.random() * 25)}%

防治建议：
1. 及时清除病株
2. 使用对应农药防治
3. 加强田间管理"""
    }
    
    private fun saveImageForInference(bitmap: Bitmap) {
        try {
            val cacheDir = cacheDir
            val tempFile = File(cacheDir, "temp_inference.jpg")
            val fos = FileOutputStream(tempFile)
            bitmap.compress(Bitmap.CompressFormat.JPEG, 90, fos)
            fos.close()
        } catch (e: Exception) {
            e.printStackTrace()
        }
    }
    
    private fun openCropDetail(cropName: String) {
        val intent = Intent(this, CropDetailActivity::class.java)
        intent.putExtra("crop_name", cropName)
        startActivity(intent)
    }
}