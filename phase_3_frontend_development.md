# 阶段三：前端开发文档

## 1. 阶段概述

### 1.1 阶段目标
完成MD2Doc项目的前端开发，包括用户认证页面、文档转换页面、响应式布局设计、动画和交互效果，确保用户能够直观、高效地使用系统进行文档转换操作。

### 1.2 阶段时间
预计用时：2周

### 1.3 阶段依赖
- 阶段一：基础架构搭建完成
- 阶段二：核心功能开发完成
- 后端API接口已实现并可访问

## 2. 用户认证页面

### 2.1 任务清单

| 任务ID | 任务描述 | 优先级 | 负责人 | 截止日期 | 状态 |
|--------|----------|--------|--------|----------|------|
| P-001  | 创建登录页面组件 | 高 | - | - | 未开始 |
| P-002  | 创建注册页面组件 | 高 | - | - | 未开始 |
| P-003  | 实现表单验证 | 高 | - | - | 未开始 |
| P-004  | 实现登录API调用 | 高 | - | - | 未开始 |
| P-005  | 实现注册API调用 | 高 | - | - | 未开始 |
| P-006  | 实现Token存储与管理 | 高 | - | - | 未开始 |
| P-007  | 实现错误提示和反馈 | 高 | - | - | 未开始 |
| P-008  | 添加表单提交动画效果 | 中 | - | - | 未开始 |
| P-009  | 测试登录/注册流程 | 高 | - | - | 未开始 |

### 2.2 技术要求

#### 2.2.1 登录页面组件
登录页面组件需要实现以下功能点：

1. 页面结构：
   - 响应式容器，垂直水平居中布局
   - 登录表单卡片，包含标题、副标题和表单内容
   - 渐变背景色，提升视觉效果

2. 表单元素：
   - 邮箱输入框：带图标，支持自动聚焦和邮箱格式验证
   - 密码输入框：带图标，支持密码可见性切换
   - 登录按钮：支持加载状态显示
   - 注册链接：跳转到注册页面

3. 表单验证：
   - 邮箱：必填，必须是有效的邮箱格式
   - 密码：必填，长度不能小于6个字符

4. 交互逻辑：
   - 表单提交时显示加载状态
   - 调用登录API进行身份验证
   - 成功后保存token到localStorage
   - 显示成功提示并跳转到转换页面
   - 失败时显示错误信息

5. 样式和动画：
   - 卡片悬停时轻微上浮效果
   - 现代化的圆角和阴影设计
   - 清晰的颜色区分，主色调为紫色系
   - 加载状态过渡动画
```

#### 2.2.2 注册页面组件
注册页面组件需要实现以下功能点：

1. 页面结构设计：
   - 响应式容器布局
   - 注册表单卡片
   - 标题和副标题展示
   - 表单组件组织
   - 错误和成功消息展示区

2. 表单元素配置：
   - 邮箱输入框（带图标、邮箱格式验证）
   - 密码输入框（带图标、密码可见性切换）
   - 确认密码输入框
   - 注册按钮（带加载状态）
   - 登录页面链接

3. 表单验证规则：
   - 邮箱验证（必填、格式正确）
   - 密码验证（必填、最小长度）
   - 密码一致性验证

4. 交互逻辑实现：
   - 注册表单提交处理
   - 加载状态控制
   - 错误信息显示
   - 成功提示与跳转
   - 表单重置功能

5. 服务集成：
   - 导入认证服务
   - API调用封装
   - 响应处理

6. 路由与状态管理：
   - 引入Vue Router
   - 页面跳转控制
   - 表单状态响应式管理
   - 表单验证规则实现
   - 异步注册处理逻辑
   - 响应式状态更新
   - 成功/失败提示消息管理

.register-form-wrapper:hover {
  transform: translateY(-5px);
}

.form-title {
  text-align: center;
  color: #667eea;
  font-size: 2rem;
  margin-bottom: 10px;
  font-weight: bold;
}

.form-subtitle {
  text-align: center;
  color: #666;
  margin-bottom: 30px;
  font-size: 1.2rem;
}

.register-form {
  width: 100%;
}

.register-button {
  width: 100%;
  padding: 12px 0;
  font-size: 1rem;
  background-color: #667eea;
  border-color: #667eea;
}

.register-button:hover {
  background-color: #5a67d8;
  border-color: #5a67d8;
}

.form-footer {
  text-align: center;
  margin-top: 20px;
  color: #666;
}

.login-link {
  color: #667eea;
  text-decoration: none;
  font-weight: 500;
  margin-left: 5px;
}

.login-link:hover {
  color: #5a67d8;
  text-decoration: underline;
}
</style>
```

#### 2.2.3 认证服务
认证服务需要实现以下功能点：

1. 基础配置：
   - 导入axios库进行HTTP请求
   - 配置API基础URL路径

2. 登录功能：
   - 方法名称：login
   - 接收参数：用户凭证（包含email和password）
   - 功能：向/api/auth/login发送POST请求
   - 返回：API响应数据

3. 注册功能：
   - 方法名称：register
   - 接收参数：用户注册数据
   - 功能：向/api/auth/register发送POST请求
   - 返回：API响应数据

4. 获取当前用户信息：
   - 方法名称：getCurrentUser
   - 功能：从localStorage获取token并添加到请求头
   - 向/api/auth/me发送GET请求
   - token不存在时抛出错误
   - 返回：用户信息数据

5. 登出功能：
   - 方法名称：logout
   - 功能：从localStorage中删除token

6. 辅助功能：
   - getToken：从localStorage获取token
   - isLoggedIn：检查用户是否已登录（token是否存在）

### 2.3 验收标准
- [ ] 登录页面组件创建完成
- [ ] 注册页面组件创建完成
- [ ] 表单验证功能正常工作
- [ ] 用户认证API调用正常工作
- [ ] Token存储与管理正常工作
- [ ] 错误提示和反馈显示正确
- [ ] 页面跳转逻辑正确
- [ ] 响应式设计适配不同屏幕

## 3. 文档转换页面

### 3.1 任务清单

| 任务ID | 任务描述 | 优先级 | 负责人 | 截止日期 | 状态 |
|--------|----------|--------|--------|----------|------|
| C-001  | 创建文档转换页面组件 | 高 | - | - | 未开始 |
| C-002  | 实现Markdown文件上传组件 | 高 | - | - | 未开始 |
| C-003  | 实现模板选择功能 | 高 | - | - | 未开始 |
| C-004  | 实现转换按钮和进度显示 | 高 | - | - | 未开始 |
| C-005  | 实现文件下载功能 | 高 | - | - | 未开始 |
| C-006  | 实现文件预览功能 | 中 | - | - | 未开始 |
| C-007  | 添加转换历史记录 | 中 | - | - | 未开始 |
| C-008  | 实现登出功能 | 高 | - | - | 未开始 |
| C-009  | 添加文件大小限制提示 | 高 | - | - | 未开始 |
| C-010  | 添加拖放上传支持 | 中 | - | - | 未开始 |
| C-011  | 编写单元测试 | 高 | - | - | 未开始 |

### 3.2 技术要求

#### 3.2.1 文档转换页面组件
文档转换页面组件需要实现以下功能点：

1. 页面布局：
   - 导航栏：显示应用标题和登出按钮
   - 主内容区：包含转换卡片，所有功能集中展示

2. 文件上传功能：
   - 支持拖放文件和点击上传两种方式
   - 仅接受 .md 格式文件
   - 文件大小限制（100KB）
   - 显示已选文件信息（名称、大小）
   - 支持移除已选文件

3. 模板选择功能：
   - 下拉选择框，支持搜索过滤
   - 远程搜索功能，避免一次性加载大量模板
   - 显示模板详细信息（名称、创建者、评分、标签）
   - 默认模板标识
   - 提供模板管理入口链接

4. 转换控制：
   - 开始转换按钮（未选择文件时禁用）
   - 转换中显示加载状态
   - 实时进度条显示
   - 进度状态文本提示

5. 结果展示：
   - 转换成功/失败提示
   - 详细结果信息
   - 成功时提供下载按钮
   - 失败时显示错误信息

6. 页面加载与权限：
   - 组件挂载时验证用户登录状态
   - Token有效性检查
   - 未登录用户重定向到登录页面
   - 页面加载时自动获取可用模板列表
        await loadAvailableTemplates()
      } catch (error) {
        // Token无效，清除并跳转到登录页
        AuthService.logout()
        router.push('/')
      }
    })
    
    // 加载可用的模板（自己创建的和已收藏的）
    // 远程搜索模板
    // 文件上传处理
    // 转换操作执行
    // 下载功能实现
    // 其他页面交互逻辑
        isLoadingTemplates.value = true
        const response = await TemplateService.getTemplates({ search: query })
        availableTemplates.value = response.templates.map(template => ({
          ...template,
          ratingValue: template.average_rating || 0
        }))
      } catch (error) {
        console.error('搜索模板失败:', error)
        ElMessage.error('搜索模板失败，请重试')
      } finally {
        isLoadingTemplates.value = false
      }
    }
    
    // 文件变更处理
    const handleFileChange = (file) => {
      selectedFile.value = file.raw
    }
    
    // 上传前验证
    const beforeUpload = (file) => {
      const isMd = file.type === 'text/markdown' || file.name.endsWith('.md')
      const isLt100k = file.size / 1024 < 100
      
      if (!isMd) {
        ElMessage.error('仅支持 .md 格式文件！')
        return false
      }
      
      if (!isLt100k) {
        ElMessage.error('文件大小不能超过 100KB！')
        return false
      }
      
      return true
    }
    
    // 移除文件
    const removeFile = () => {
      selectedFile.value = null
      if (uploadRef.value) {
        uploadRef.value.clearFiles()
      }
      conversionResult.value = null
    }
    
    // 开始转换
    const handleConvert = async () => {
      if (!selectedFile.value) return
      
      try {
        isConverting.value = true
        conversionProgress.value = 0
        progressMessage.value = '准备转换...'
        conversionResult.value = null
        
        // 模拟进度更新
        const progressInterval = setInterval(() => {
          if (conversionProgress.value < 90) {
            conversionProgress.value += 10
            
            if (conversionProgress.value < 30) {
              progressMessage.value = '正在解析Markdown文件...'
            } else if (conversionProgress.value < 60) {
              progressMessage.value = '正在应用模板样式...'
            } else {
              progressMessage.value = '正在生成Word文档...'
            }
          }
        }, 300)
        
        // 创建FormData对象
        const formData = new FormData()
        formData.append('file', selectedFile.value)
        if (selectedTemplateId.value) {
          formData.append('template_id', selectedTemplateId.value)
        }
        
        // 调用转换API
        const result = await ConvertService.convertMarkdownToWord(formData)
        
        // 清除进度更新
        clearInterval(progressInterval)
        
        // 完成进度
        conversionProgress.value = 100
        progressStatus.value = 'success'
        progressMessage.value = '转换完成！'
        
        // 保存转换结果
        conversionResult.value = result
        
        // 3秒后隐藏进度条
        setTimeout(() => {
          isConverting.value = false
          conversionProgress.value = 0
        }, 3000)
      } catch (error) {
        isConverting.value = false
        conversionProgress.value = 0
        
        console.error('转换失败:', error)
        conversionResult.value = {
          success: false,
          message: error.response?.data?.detail || '转换过程中发生错误，请重试'
        }
      }
    }
    
    // 下载文件
    const handleDownload = async () => {
      if (!conversionResult.value?.success || !conversionResult.value?.file_id) return
      
      try {
        await ConvertService.downloadFile(conversionResult.value.file_id)
      } catch (error) {
        console.error('下载失败:', error)
        ElMessage.error('文件下载失败，请重试')
      }
    }
    
7. 组件方法与功能实现：
   - 文件处理：文件选择、上传前验证、移除文件
   - 转换流程：处理转换请求、跟踪进度、结果处理
   - 文件下载：处理转换后的文件下载
   - 用户登出：清除认证信息并跳转到登录页面
   - 辅助功能：文件大小格式化、模板加载与搜索

8. 样式设计：
   - 整体布局：采用卡片式设计，响应式布局适配不同设备
   - 导航栏：固定顶部，包含品牌标识和操作按钮
   - 主内容区：居中显示转换卡片，设置最大宽度
   - 交互样式：悬停效果、过渡动画、加载状态
   - 颜色方案：主色调使用#667eea，辅以灰色调
   - 动画效果：结果区域淡入动画，卡片悬停上移效果
   - 响应式适配：针对小屏设备调整内边距和布局
```

#### 3.2.2 转换服务
转换服务需要实现以下功能点：

1. 基础配置：
   - 导入axios库进行HTTP请求
   - 导入认证服务获取token
   - API基础URL配置（/api/convert）

2. HTTP客户端设置：
   - 创建axios实例
   - 添加请求拦截器
   - 自动添加JWT认证token到请求头

3. Markdown转Word功能：
   - 方法名称：convertMarkdownToWord
   - 接收参数：FormData对象（包含文件和模板ID）
   - 设置multipart/form-data内容类型
   - 向/api/convert/markdown-to-word发送POST请求
   - 错误处理和异常抛出

4. 文件下载功能：
   - 方法名称：downloadFile
   - 接收参数：fileId
   - 设置响应类型为blob（二进制数据）
   - 向/api/convert/download/{fileId}发送GET请求
   - 创建临时下载链接
   - 自动触发浏览器下载
   - 资源清理（移除临时链接和DOM元素）

5. 错误处理机制：
   - Promise异常捕获
   - 错误向上传递
   - 保留原始错误信息

### 3.2.3 模板服务
模板服务需要实现以下功能点：

1. 基础配置：
   - 导入axios库进行HTTP请求
   - 导入认证服务获取token
   - API基础URL配置（/api/templates）

2. HTTP客户端设置：
   - 创建axios实例
   - 添加请求拦截器
   - 自动添加JWT认证token到请求头

3. 模板获取功能：
   - 方法名称：getTemplates
   - 支持搜索、过滤参数
   - 分页支持
   - 返回模板列表数据

4. 模板操作功能：
   - 收藏模板
   - 取消收藏
   - 模板评分
   - 模板管理操作

5. 错误处理机制：
   - Promise异常捕获
    - 错误向上传递
    - 保留原始错误信息

模板服务需要实现以下功能点：

1. 模板操作：
   - 创建模板：提交模板数据（名称、内容、标签等）到后端
   - 获取模板列表：支持分页、搜索和标签筛选
   - 获取单个模板：根据ID获取模板详情
   - 更新模板：修改现有模板的信息
   - 删除模板：移除不再需要的模板
   - 收藏/取消收藏模板：管理用户收藏

2. 模板评分与评论：
   - 评分模板：提交1-5星评分
   - 获取模板评论：支持分页查看评论
   - 评论模板：添加用户评论内容

3. 标签管理：
   - 获取标签列表：获取所有可用标签

4. 用户设置：
   - 设置默认模板：设置用户的默认转换模板

5. 通用特性：
   - 所有方法返回Promise对象
   - 错误处理：捕获并抛出API错误
   - 使用统一的API客户端处理请求
```

### 3.3 验收标准
- [ ] 文档转换页面组件创建完成
- [ ] Markdown文件上传功能正常工作
- [ ] 模板选择功能正常工作（支持搜索和筛选）
- [ ] 转换进度显示正常工作
- [ ] 文件下载功能正常工作
- [ ] 登出功能正常工作
- [ ] 文件大小限制提示显示正确
- [ ] 拖放上传功能正常工作
- [ ] 页面响应式设计适配不同屏幕
- [ ] 模板创建后立即可用，无需等待审核

## 4. 全局组件与工具

### 4.1 任务清单

| 任务ID | 任务描述 | 优先级 | 负责人 | 截止日期 | 状态 |
|--------|----------|--------|--------|----------|------|
| G-001  | 创建API响应拦截器 | 高 | - | - | 未开始 |
| G-002  | 创建全局错误处理组件 | 高 | - | - | 未开始 |
| G-003  | 创建加载状态组件 | 中 | - | - | 未开始 |
| G-004  | 配置全局样式 | 高 | - | - | 未开始 |
| G-005  | 创建通用工具函数 | 中 | - | - | 未开始 |
| G-006  | 创建模板样式编辑器组件 | 高 | - | - | 未开始 |
| G-007  | 创建模板预览组件 | 高 | - | - | 未开始 |
| G-008  | 创建评分和评论组件 | 中 | - | - | 未开始 |

### 4.2 技术要求

#### 4.2.1 全局错误处理组件
全局错误处理组件需要实现以下功能点：

1. 组件结构：
   - 错误提示容器：显示错误图标、消息文本和关闭按钮
   - 淡入淡出过渡效果
   - 可配置的固定/非固定位置

2. 配置项：
   - 错误消息：通过props接收并显示
   - 显示时长：可配置自动消失的时间（默认3秒）
   - 固定位置：可配置是否使用固定定位

3. 交互功能：
   - 自动消失：定时后自动关闭
   - 手动关闭：点击关闭按钮立即关闭
   - 事件触发：关闭时发出close事件通知父组件

4. 生命周期管理：
   - 消息变化监听：当消息更新时重新启动定时器
   - 组件卸载前清理：清除定时器避免内存泄漏

5. 样式设计：
   - 视觉样式：红色系错误提示，包含边框和背景色
   - 固定位置布局：右上角浮动显示，带阴影效果
   - 响应式布局：限制最大宽度，支持文本换行
   - 动画效果：淡入淡出过渡
  /* 更多样式定义... */
```

#### 4.2.2 全局样式配置
```css
/* src/assets/main.css */
/* 全局重置样式 */
/* 更多样式定义... */
```

全局样式需要实现以下功能点：

1. 动画效果：
   - 滑动过渡动画：定义slide-up进入和离开的过渡效果
   - 组件动画：支持元素上下滑动和平滑透明度变化

2. 排版工具类：
   - 文本对齐类：提供左对齐、居中、右对齐工具类
   - 间距工具类：提供不同尺寸的margin工具类（mt、mb、ml、mr系列）

3. 响应式工具：
   - 设备可见性控制：提供在移动设备或桌面设备上隐藏元素的类
   - 断点设置：使用768px作为移动端和桌面端的分界点

```

#### 4.2.3 通用工具函数
通用工具函数需要实现以下功能点：

1. 日期时间处理：
   - 日期格式化：支持自定义格式模板，格式化各种时间输入（Date对象、字符串、时间戳）
   - 格式占位符：支持YYYY、MM、DD、HH、mm、ss等格式占位符

2. 文件处理：
   - 文件大小格式化：将字节数转换为人类可读的格式（Bytes、KB、MB、GB）
   - 文件扩展名提取：从文件名中提取扩展名（不含点号）

3. 数据验证：
   - 邮箱格式验证：使用正则表达式验证邮箱地址格式
   - 密码强度检查：评估密码强度（长度、大小写、数字、特殊字符）
   - 强度分级：将密码强度分为5个等级，返回对应的文本描述

4. 函数工具：
   - 节流函数：限制函数在短时间内的调用频率
   - 防抖函数：延迟函数执行，直到用户停止操作指定时间
   - 唯一ID生成：生成基于时间戳和随机数的唯一标识符

5. 通用特性：
   - 模块化设计：每个函数独立导出，按需引入
   - 参数验证：提供合理的默认值和参数处理
   - 错误处理：处理边界情况（如0字节、无效日期等）

### 4.3 验收标准
- [ ] API响应拦截器配置完成
- [ ] 全局错误处理组件创建完成
- [ ] 加载状态组件创建完成
- [ ] 全局样式配置完成
- [ ] 通用工具函数创建完成
- [ ] 所有组件能够正确集成

## 5. 阶段测试与验证

### 5.1 功能测试
1. **用户认证流程测试**
   - 测试用户注册、登录、登出功能
   - 测试无效凭据处理
   - 测试会话过期处理

2. **文档转换功能测试**
   - 测试文件上传功能
   - 测试文档转换功能
   - 测试文件下载功能
   - 测试模板选择功能

3. **UI交互测试**
   - 测试表单验证反馈
   - 测试加载状态和进度条
   - 测试错误提示和成功消息
   - 测试拖放上传功能

### 5.2 技术验证
1. **响应式设计测试**
   - 在不同屏幕尺寸下测试页面布局
   - 确保在移动设备上功能正常

2. **性能测试**
   - 测试页面加载速度
   - 测试文件上传和转换性能

3. **代码质量检查**
   - 运行ESLint检查
   - 确保代码符合Vue最佳实践

## 6. 阶段交付物

### 6.1 文档交付物
- [ ] 前端开发文档（本文件）
- [ ] 用户界面设计文档
- [ ] 前端组件说明文档

### 6.2 代码交付物
- [ ] 用户认证页面代码
- [ ] 文档转换页面代码
- [ ] 全局组件代码
- [ ] 样式文件
- [ ] 服务和工具函数

### 6.3 其他交付物
- [ ] 前端单元测试
- [ ] 前端构建配置

## 7. 阶段完成检查清单

### 7.1 技术完成度
- [ ] 用户认证页面开发完成
- [ ] 文档转换页面开发完成
- [ ] 全局组件开发完成
- [ ] 样式和响应式设计完成
- [ ] 服务和工具函数开发完成

### 7.2 功能完成度
- [ ] 用户注册、登录、登出功能正常
- [ ] 文件上传和转换功能正常
- [ ] 文件下载功能正常
- [ ] 模板选择功能正常
- [ ] 错误处理和用户反馈正常

### 7.3 文档完成度
- [ ] 阶段三文档完成
- [ ] 组件文档完成

### 7.4 下一阶段准备
- [ ] 阶段四任务分解完成
- [ ] 测试用例准备完成

---

本文档提供了MD2Doc项目第三阶段的详细规划和指导。请在开发过程中严格按照本文档的要求进行实施，并在阶段结束时对照验收标准进行检查，确保所有任务都已完成，为最终的测试与部署阶段做好准备。