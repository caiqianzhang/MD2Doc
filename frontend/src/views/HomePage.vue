<template>
  <div class="home-container">
    <el-container>
      <el-header>
        <div class="header-content">
          <div class="logo">Md2Doc</div>
          <div class="user-info">
            <span>欢迎，{{ username }}</span>
            <el-button type="text" @click="handleLogout">退出登录</el-button>
          </div>
        </div>
      </el-header>
      <el-main>
        <el-card shadow="hover">
          <template #header>
            <div class="card-header">
              <span>文档转换中心</span>
            </div>
          </template>
          <div class="welcome-message">
            <h2>欢迎使用Md2Doc文档转换工具</h2>
            <p>您可以在这里上传Markdown文档，转换为各种格式的文档。</p>
          </div>
          <el-upload
            class="upload-demo"
            drag
            action="/api/documents/upload"
            :headers="{ Authorization: `Bearer ${token}` }"
            :on-success="handleUploadSuccess"
            :on-error="handleUploadError"
            accept=".md"
            :limit="1"
          >
            <i class="el-icon-upload"></i>
            <div class="el-upload__text">
              将Markdown文件拖到此处，或 <em>点击上传</em>
            </div>
            <div class="el-upload__tip" slot="tip">
              只能上传 .md 文件，单个文件大小不超过 10MB
            </div>
          </el-upload>
        </el-card>
      </el-main>
    </el-container>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';

export default {
  name: 'HomePage',
  setup() {
    const router = useRouter();
    const username = ref('');
    const token = ref('');
    
    onMounted(() => {
      // 从localStorage获取用户信息
      const storedUsername = localStorage.getItem('username');
      const storedToken = localStorage.getItem('token');
      
      if (storedUsername && storedToken) {
        username.value = storedUsername;
        token.value = storedToken;
      } else {
        // 如果没有用户信息，跳转到登录页
        router.push('/login');
      }
    });
    
    const handleLogout = () => {
      // 清除本地存储的用户信息
      localStorage.removeItem('token');
      localStorage.removeItem('username');
      // 跳转到登录页
      router.push('/login');
      ElMessage.success('已退出登录');
    };
    
    const handleUploadSuccess = (response) => {
      ElMessage.success('文件上传成功');
      // 这里可以处理上传成功后的逻辑，比如显示转换结果等
    };
    
    const handleUploadError = (error) => {
      ElMessage.error('文件上传失败');
      console.error('Upload error:', error);
    };
    
    return {
      username,
      token,
      handleLogout,
      handleUploadSuccess,
      handleUploadError
    };
  }
};
</script>

<style scoped>
.home-container {
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 100%;
}

.logo {
  font-size: 24px;
  font-weight: bold;
  color: #409EFF;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 20px;
}

.welcome-message {
  text-align: center;
  margin-bottom: 30px;
}

.welcome-message h2 {
  margin-bottom: 10px;
}

.upload-demo {
  margin-top: 20px;
}

:deep(.el-card__body) {
  padding: 40px;
}
</style>
