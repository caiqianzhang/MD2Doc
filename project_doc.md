# MD2Doc 项目文档

## 1. 项目概述

### 1.1 项目背景
在日常工作和学习中，Markdown格式因其简洁、易读、易写的特性被广泛使用。然而，在某些正式场合（如工作报告、学术论文等），Word文档仍然是主流的文档格式。为了满足用户快速将Markdown文档转换为Word文档的需求，我们开发了MD2Doc项目。

### 1.2 项目目标
- 开发一个基于Web的Markdown转Word文档转换工具
- 支持保留Markdown中的表格、图片、代码块等格式
- 提供自定义Word文档样式模板的功能
- 实现简单的用户认证系统
- 支持Docker容器化部署

### 1.3 项目范围
- 仅支持单个Markdown文件的转换
- 文件大小限制为100KB
- 不需要提供文件转换历史记录

## 2. 技术架构

### 2.1 技术栈

#### 后端
- **框架**：FastAPI
- **语言**：Python 3.9+
- **Markdown处理**：python-docx, markdown
- **认证**：JWT (JSON Web Token)
- **数据库**：SQLite（开发环境）/ PostgreSQL（生产环境）

#### 前端
- **框架**：Vue 3
- **构建工具**：Vite
- **UI组件库**：Element Plus
- **状态管理**：Pinia
- **HTTP客户端**：Axios

#### 部署
- **容器化**：Docker, Docker Compose

### 2.2 系统架构图

```
┌───────────────┐      ┌───────────────┐      ┌───────────────┐
│   前端应用    │      │   API网关     │      │   后端服务    │
│  (Vue 3 +     │◄────►│  (CORS配置,   │◄────►│  (FastAPI,    │
│   Element Plus)│      │  请求路由)    │      │   python-docx)│
└───────────────┘      └───────────────┘      └───────────────┘
                                                       │
                                                       ▼
                                               ┌───────────────┐
                                               │   数据库      │
                                               │ (SQLite/PostgreSQL) │
                                               └───────────────┘
```

## 3. 功能设计

### 3.1 用户认证模块

#### 3.1.1 用户注册
- 用户可以通过邮箱和密码注册账号
- 密码采用哈希存储，确保安全性
- 注册时进行邮箱格式验证

#### 3.1.2 用户登录
- 用户可以通过邮箱和密码登录
- 登录成功后返回JWT token
- Token设置过期时间（默认24小时）

#### 3.1.3 Token验证
- 所有需要认证的API请求需要在请求头中携带有效的JWT token
- 后端服务验证token的有效性和过期时间

### 3.2 文件上传与转换模块

#### 3.2.1 文件上传
- 支持上传单个Markdown文件（.md后缀）
- 限制文件大小不超过100KB
- 对上传的文件进行安全检查

#### 3.2.2 Markdown解析
- 使用markdown库解析Markdown内容
- 处理Markdown中的表格、代码块、图片等特殊元素

#### 3.2.3 Word文档生成
- 使用python-docx创建Word文档
- 根据解析结果，将Markdown内容转换为对应的Word格式
- 支持自定义样式模板的应用

#### 3.2.4 转换结果下载
- 将生成的Word文档提供给用户下载
- 转换完成后清理临时文件

### 3.3 模板管理模块

#### 3.3.1 自定义模板创建
- 用户可以创建自定义Word样式模板
- 非管理员用户最多可创建10个模板
- 管理员用户无创建数量限制
- 模板以JSON格式存储，大小限制为100KB
- 模板默认私有，创建者可手动设置为公开
- 模板创建后即可使用，无需审核

#### 3.3.2 模板收藏功能
- 用户可以收藏其他用户创建的公开模板
- 用户可以取消已收藏的模板
- 收藏数量无限制
- 用户只能使用自己创建或收藏的模板

#### 3.3.3 模板评分与评论
- 用户可以对模板进行1-5星评分
- 支持多次评分，取最新评分
- 用户可以对模板进行评论
- 管理员可以管理所有模板（修改、删除）

#### 3.3.4 模板搜索与分类
- 支持按名称、创建者、描述搜索模板
- 支持通过标签筛选模板
- 标签由管理员预设，支持一个模板多个标签

#### 3.3.5 模板使用统计
- 统计模板的使用次数
- 提供模板使用情况的数据分析

#### 3.3.6 模板预览
- 为每个模板预先生成示例文档
- 示例文档内容由管理员配置

#### 3.3.7 默认模板设置
- 系统提供默认模板
- 用户可以设置自己常用的模板为默认模板

## 4. 数据库设计

### 4.1 用户表 (users)

| 字段名 | 数据类型 | 约束 | 描述 |
|--------|----------|------|------|
| id | INTEGER | PRIMARY KEY | 用户ID |
| email | VARCHAR(255) | UNIQUE NOT NULL | 邮箱 |
| password_hash | VARCHAR(255) | NOT NULL | 哈希后的密码 |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 更新时间 |

### 4.2 模板表 (templates)

| 字段名 | 数据类型 | 约束 | 描述 |
|--------|----------|------|------|
| id | INTEGER | PRIMARY KEY | 模板ID |
| name | VARCHAR(100) | NOT NULL | 模板名称 |
| description | TEXT | | 模板描述 |
| content | TEXT | NOT NULL | 模板JSON内容 |
| is_public | BOOLEAN | DEFAULT FALSE | 是否公开 |
| is_default | BOOLEAN | DEFAULT FALSE | 是否为系统默认模板 |
| usage_count | INTEGER | DEFAULT 0 | 使用次数 |
| created_by | INTEGER | FOREIGN KEY REFERENCES users(id) | 创建者ID |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 更新时间 |

### 4.3 模板收藏表 (template_favorites)

| 字段名 | 数据类型 | 约束 | 描述 |
|--------|----------|------|------|
| id | INTEGER | PRIMARY KEY | 收藏ID |
| user_id | INTEGER | FOREIGN KEY REFERENCES users(id) | 用户ID |
| template_id | INTEGER | FOREIGN KEY REFERENCES templates(id) | 模板ID |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 收藏时间 |

### 4.4 模板评分表 (template_ratings)

| 字段名 | 数据类型 | 约束 | 描述 |
|--------|----------|------|------|
| id | INTEGER | PRIMARY KEY | 评分ID |
| user_id | INTEGER | FOREIGN KEY REFERENCES users(id) | 用户ID |
| template_id | INTEGER | FOREIGN KEY REFERENCES templates(id) | 模板ID |
| rating | INTEGER | CHECK (rating BETWEEN 1 AND 5) | 评分（1-5星） |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 评分时间 |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 更新时间 |

### 4.5 模板评论表 (template_comments)

| 字段名 | 数据类型 | 约束 | 描述 |
|--------|----------|------|------|
| id | INTEGER | PRIMARY KEY | 评论ID |
| user_id | INTEGER | FOREIGN KEY REFERENCES users(id) | 用户ID |
| template_id | INTEGER | FOREIGN KEY REFERENCES templates(id) | 模板ID |
| content | TEXT | NOT NULL | 评论内容 |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 评论时间 |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 更新时间 |

### 4.6 标签表 (tags)

| 字段名 | 数据类型 | 约束 | 描述 |
|--------|----------|------|------|
| id | INTEGER | PRIMARY KEY | 标签ID |
| name | VARCHAR(50) | UNIQUE NOT NULL | 标签名称 |
| created_by | INTEGER | FOREIGN KEY REFERENCES users(id) | 创建者ID（管理员） |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

### 4.7 模板标签关联表 (template_tags)

| 字段名 | 数据类型 | 约束 | 描述 |
|--------|----------|------|------|
| template_id | INTEGER | FOREIGN KEY REFERENCES templates(id) | 模板ID |
| tag_id | INTEGER | FOREIGN KEY REFERENCES tags(id) | 标签ID |
| PRIMARY KEY | (template_id, tag_id) | | 复合主键 |

## 5. API接口设计

### 5.1 用户认证接口

#### 5.1.1 注册接口
- **URL**: `/api/auth/register`
- **方法**: `POST`
- **请求体**:
  ```json
  {
    "email": "user@example.com",
    "password": "password123"
  }
  ```
- **成功响应**:
  ```json
  {
    "status": "success",
    "message": "注册成功"
  }
  ```

#### 5.1.2 登录接口
- **URL**: `/api/auth/login`
- **方法**: `POST`
- **请求体**:
  ```json
  {
    "email": "user@example.com",
    "password": "password123"
  }
  ```
- **成功响应**:
  ```json
  {
    "status": "success",
    "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "token_type": "bearer"
  }
  ```

### 5.2 文件转换接口

#### 5.2.1 转换文件接口
- **URL**: `/api/convert`
- **方法**: `POST`
- **请求头**: `Authorization: Bearer {token}`
- **请求体**: `multipart/form-data`
  - `file`: Markdown文件
  - `template_id`: 模板ID（可选）
- **成功响应**: Word文件下载

### 5.3 模板管理接口

#### 5.3.1 获取模板列表接口
- **URL**: `/api/templates`
- **方法**: `GET`
- **请求头**: `Authorization: Bearer {token}`
- **查询参数**:
  - `search`: 搜索关键词（可选，搜索名称、描述）
  - `tag_id`: 标签ID（可选，筛选特定标签的模板）
  - `is_public`: 是否公开（可选，true/false）
  - `is_favorite`: 是否收藏（可选，true/false）
  - `page`: 页码（可选，默认1）
  - `limit`: 每页数量（可选，默认10）
- **成功响应**:
  ```json
  {
    "templates": [
      {
        "id": 1,
        "name": "默认模板",
        "description": "系统默认样式模板",
        "is_public": true,
        "is_default": true,
        "usage_count": 150,
        "average_rating": 4.5,
        "created_by": "system",
        "created_at": "2023-01-01T00:00:00Z",
        "tags": ["默认", "基础"]
      },
      {
        "id": 2,
        "name": "学术论文模板",
        "description": "适用于学术论文的样式模板",
        "is_public": true,
        "is_default": false,
        "usage_count": 85,
        "average_rating": 4.8,
        "created_by": "admin",
        "created_at": "2023-01-10T10:00:00Z",
        "tags": ["学术", "正式"]
      }
    ],
    "total": 50,
    "page": 1,
    "pages": 5
  }
  ```

#### 5.3.2 创建模板接口
- **URL**: `/api/templates`
- **方法**: `POST`
- **请求头**: `Authorization: Bearer {token}`
- **请求体**:
  ```json
  {
    "name": "自定义模板",
    "description": "我的个人风格模板",
    "content": "{\"heading1\": {...}, \"paragraph\": {...}}",
    "is_public": false,
    "tag_ids": [1, 3]
  }
  ```
- **成功响应**:
  ```json
  {
    "status": "success",
    "message": "模板创建成功",
    "template": {
      "id": 3,
      "name": "自定义模板",
      "description": "我的个人风格模板",
      "is_public": false,
      "created_by": "user123",
      "created_at": "2023-05-01T14:30:00Z"
    }
  }
  ```

#### 5.3.3 获取模板详情接口
- **URL**: `/api/templates/{template_id}`
- **方法**: `GET`
- **请求头**: `Authorization: Bearer {token}`
- **成功响应**:
  ```json
  {
    "template": {
      "id": 1,
      "name": "默认模板",
      "description": "系统默认样式模板",
      "content": "{\"heading1\": {...}, \"paragraph\": {...}}",
      "is_public": true,
      "is_default": true,
      "usage_count": 150,
      "average_rating": 4.5,
      "current_user_rating": 5,
      "is_favorite": true,
      "created_by": "system",
      "created_at": "2023-01-01T00:00:00Z",
      "updated_at": "2023-01-01T00:00:00Z",
      "tags": ["默认", "基础"]
    }
  }
  ```

#### 5.3.4 更新模板接口
- **URL**: `/api/templates/{template_id}`
- **方法**: `PUT`
- **请求头**: `Authorization: Bearer {token}`
- **请求体**:
  ```json
  {
    "name": "更新后的模板名",
    "description": "更新后的描述",
    "content": "{\"heading1\": {...}, \"paragraph\": {...}}",
    "is_public": true,
    "tag_ids": [1, 2, 3]
  }
  ```
- **成功响应**:
  ```json
  {
    "status": "success",
    "message": "模板更新成功"
  }
  ```

#### 5.3.5 删除模板接口
- **URL**: `/api/templates/{template_id}`
- **方法**: `DELETE`
- **请求头**: `Authorization: Bearer {token}`
- **成功响应**:
  ```json
  {
    "status": "success",
    "message": "模板删除成功"
  }
  ```

#### 5.3.6 收藏模板接口
- **URL**: `/api/templates/{template_id}/favorite`
- **方法**: `POST`
- **请求头**: `Authorization: Bearer {token}`
- **成功响应**:
  ```json
  {
    "status": "success",
    "message": "模板收藏成功"
  }
  ```

#### 5.3.7 取消收藏模板接口
- **URL**: `/api/templates/{template_id}/favorite`
- **方法**: `DELETE`
- **请求头**: `Authorization: Bearer {token}`
- **成功响应**:
  ```json
  {
    "status": "success",
    "message": "取消收藏成功"
  }
  ```

#### 5.3.8 评分模板接口
- **URL**: `/api/templates/{template_id}/rate`
- **方法**: `POST`
- **请求头**: `Authorization: Bearer {token}`
- **请求体**:
  ```json
  {
    "rating": 5
  }
  ```
- **成功响应**:
  ```json
  {
    "status": "success",
    "message": "评分成功"
  }
  ```

#### 5.3.9 评论模板接口
- **URL**: `/api/templates/{template_id}/comments`
- **方法**: `POST`
- **请求头**: `Authorization: Bearer {token}`
- **请求体**:
  ```json
  {
    "content": "这个模板非常好用！"
  }
  ```
- **成功响应**:
  ```json
  {
    "status": "success",
    "message": "评论成功",
    "comment": {
      "id": 1,
      "content": "这个模板非常好用！",
      "created_by": "user123",
      "created_at": "2023-05-01T15:30:00Z"
    }
  }
  ```

#### 5.3.10 获取模板评论列表接口
- **URL**: `/api/templates/{template_id}/comments`
- **方法**: `GET`
- **请求头**: `Authorization: Bearer {token}`
- **查询参数**:
  - `page`: 页码（可选，默认1）
  - `limit`: 每页数量（可选，默认10）
- **成功响应**:
  ```json
  {
    "comments": [
      {
        "id": 1,
        "content": "这个模板非常好用！",
        "created_by": "user123",
        "created_at": "2023-05-01T15:30:00Z"
      },
      {
        "id": 2,
        "content": "样式很美观，适合正式场合",
        "created_by": "user456",
        "created_at": "2023-05-02T10:15:00Z"
      }
    ],
    "total": 25,
    "page": 1,
    "pages": 3
  }
  ```

#### 5.3.11 设置默认模板接口
- **URL**: `/api/users/settings/default-template`
- **方法**: `PUT`
- **请求头**: `Authorization: Bearer {token}`
- **请求体**:
  ```json
  {
    "template_id": 1
  }
  ```
- **成功响应**:
  ```json
  {
    "status": "success",
    "message": "默认模板设置成功"
  }
  ```

#### 5.3.12 获取标签列表接口
- **URL**: `/api/tags`
- **方法**: `GET`
- **请求头**: `Authorization: Bearer {token}`
- **成功响应**:
  ```json
  {
    "tags": [
      {"id": 1, "name": "默认"},
      {"id": 2, "name": "学术"},
      {"id": 3, "name": "正式"},
      {"id": 4, "name": "简洁"},
      {"id": 5, "name": "创意"}
    ]
  }
  ```

## 6. 项目结构

### 6.1 后端项目结构

```
backend/
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── convert.py
│   │   └── templates.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── security.py
│   │   └── database.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── template.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── converter.py
│   │   └── template_service.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── template.py
│   ├── templates/
│   │   └── default.docx
│   └── __init__.py
├── main.py
├── requirements.txt
├── .env.example
└── Dockerfile
```

### 6.2 前端项目结构

```
frontend/
├── public/
├── src/
│   ├── assets/
│   ├── components/
│   │   ├── AuthForm.vue
│   │   ├── FileUploader.vue
│   │   └── TemplateSelector.vue
│   ├── composables/
│   │   └── useAuth.js
│   ├── router/
│   │   └── index.js
│   ├── stores/
│   │   └── auth.js
│   ├── services/
│   │   └── api.js
│   ├── views/
│   │   ├── Login.vue
│   │   ├── Register.vue
│   │   └── Convert.vue
│   ├── App.vue
│   └── main.js
├── vite.config.js
├── package.json
└── Dockerfile
```

## 7. 部署方案

### 7.1 Docker容器化

#### 7.1.1 后端Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### 7.1.2 前端Dockerfile

```dockerfile
FROM node:16-alpine as build

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
```

#### 7.1.3 Docker Compose配置

```yaml
version: '3'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=sqlite:///./app.db
      - SECRET_KEY=your-secret-key-here
    volumes:
      - ./backend:/app

  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - backend
```

### 7.2 环境变量配置

#### 7.2.1 后端环境变量 (.env)

```dotenv
# 数据库连接信息
DATABASE_URL=sqlite:///./app.db

# JWT配置
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# 文件上传配置
MAX_FILE_SIZE=102400
UPLOAD_FOLDER=/tmp/uploads

# 模板配置
TEMPLATE_FOLDER=/app/app/templates
```

### 7.3 部署步骤

1. 克隆项目代码
2. 配置环境变量文件
3. 构建Docker镜像
4. 启动Docker容器

```bash
# 克隆项目
git clone <项目仓库地址>
cd md2doc

# 配置环境变量
cp backend/.env.example backend/.env
# 编辑.env文件，设置相应的配置

# 构建并启动容器
docker-compose up -d --build
```

## 8. 开发指南

### 8.1 开发环境搭建

#### 8.1.1 后端开发环境

```bash
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 启动开发服务器
uvicorn main:app --reload
```

#### 8.1.2 前端开发环境

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

### 8.2 代码规范

#### 8.2.1 Python代码规范
- 使用black进行代码格式化
- 使用flake8进行代码检查
- 遵循PEP 8规范

#### 8.2.2 JavaScript/Vue代码规范
- 使用ESLint进行代码检查
- 使用Prettier进行代码格式化
- 遵循Vue官方推荐的编码风格

## 9. 测试计划

### 9.1 单元测试
- 对核心功能模块进行单元测试
- 测试覆盖率目标：80%以上

### 9.2 集成测试
- 测试API接口的正确性
- 测试用户认证流程
- 测试文件上传与转换功能

### 9.3 测试工具
- 后端：pytest
- 前端：Jest, Vue Test Utils
- API测试：Postman

## 10. 风险评估与应对策略

| 风险项 | 可能性 | 影响程度 | 应对策略 |
|--------|--------|----------|----------|
| Markdown解析不完整 | 中 | 中 | 针对复杂格式进行特殊处理，逐步优化解析算法 |
| 大文件处理超时 | 低 | 高 | 设置文件大小限制，优化转换算法 |
| 安全漏洞 | 低 | 高 | 定期更新依赖包，进行安全审计 |
| Docker环境配置问题 | 中 | 中 | 提供详细的部署文档和配置示例 |

## 11. 项目计划

### 11.1 阶段一：基础架构搭建（预计1周）
- 创建项目结构
- 设置开发环境
- 实现基础认证功能

### 11.2 阶段二：核心功能开发（预计2周）
- 实现Markdown转Word核心功能
- 开发文件上传与下载功能
- 实现基于JSON的自定义样式模板支持
- 实现模板CRUD、收藏、评分、评论功能
- 实现模板搜索和标签管理功能
- 实现模板使用统计功能

### 11.3 阶段三：前端开发（预计1周）
- 开发用户界面
- 实现与后端API的交互
- 优化用户体验

### 11.4 阶段四：测试与部署（预计1周）
- 进行单元测试和集成测试
- 配置Docker环境
- 部署到测试环境

## 12. 维护与更新计划

- 定期更新依赖包，修复安全漏洞
- 收集用户反馈，持续优化功能
- 根据实际使用情况，优化性能

## 13. 参考资料

- [FastAPI官方文档](https://fastapi.tiangolo.com/)
- [Vue 3官方文档](https://vuejs.org/)
- [python-docx文档](https://python-docx.readthedocs.io/)
- [JWT认证指南](https://jwt.io/introduction/)
- [Docker官方文档](https://docs.docker.com/)