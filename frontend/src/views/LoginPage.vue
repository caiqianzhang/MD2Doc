<template>
  <div class="login-container">
    <el-card class="login-form" shadow="hover">
      <template #header>
        <div class="card-header">
          <span>用户登录</span>
        </div>
      </template>
      <el-form :model="loginForm" :rules="rules" ref="loginFormRef">
        <el-form-item label="邮箱" prop="username">
          <el-input v-model="loginForm.username" placeholder="请输入邮箱" prefix-icon="el-icon-message"></el-input>
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="loginForm.password" type="password" placeholder="请输入密码" prefix-icon="el-icon-lock"></el-input>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleLogin" :loading="loading" style="width: 100%">登录</el-button>
        </el-form-item>
        <el-form-item>
          <div class="register-link">
            还没有账号？<router-link to="/register">立即注册</router-link>
          </div>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';

export default {
  name: 'LoginPage',
  setup() {
    const router = useRouter();
    const loginForm = ref({
      username: '',
      password: ''
    });
    const loading = ref(false);
    const loginFormRef = ref(null);
    
    const rules = {
      username: [
        { required: true, message: '请输入邮箱', trigger: 'blur' },
        { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
      ],
      password: [
        { required: true, message: '请输入密码', trigger: 'blur' },
        { min: 6, message: '密码长度不能少于6位', trigger: 'blur' }
      ]
    };
    
    const handleLogin = async () => {
      loginFormRef.value.validate(async (valid) => {
        if (valid) {
          loading.value = true;
          try {
            // 构建符合OAuth2PasswordRequestForm格式的数据
            const formData = new FormData();
            formData.append('username', loginForm.value.username);
            formData.append('password', loginForm.value.password);
            
            const response = await axios.post('/api/auth/login', formData, {
              headers: {
                'Content-Type': 'application/x-www-form-urlencoded'
              }
            });
            localStorage.setItem('token', response.data.access_token);
            localStorage.setItem('username', loginForm.value.username);
            router.push('/');
          } catch (error) {
            ElMessage.error(error.response?.data?.detail || '登录失败，请检查用户名和密码');
          } finally {
            loading.value = false;
          }
        }
      });
    };
    
    return {
      loginForm,
      loading,
      rules,
      loginFormRef,
      handleLogin
    };
  }
};
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background-color: #f5f7fa;
}

.login-form {
  width: 400px;
}

.card-header {
  display: flex;
  justify-content: center;
  font-size: 20px;
  font-weight: bold;
}

.register-link {
  text-align: center;
}
</style>
