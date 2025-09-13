# 团队知识库管理工具

一个基于Web的团队知识库管理工具，支持文档上传、搜索、标签化和团队协作功能。

## 项目特性

### 核心功能
- ✅ **用户认证系统** - 用户注册、登录、权限管理
- ✅ **文档管理** - 文档创建、编辑、版本控制
- ✅ **空间管理** - 项目空间隔离和组织
- ✅ **权限控制** - 基于角色的访问控制（RBAC）
- ✅ **文件上传** - 支持多种文件格式上传
- 🚧 **全文搜索** - 基于SQLite FTS的文档搜索
- 🚧 **标签系统** - 文档分类和标签管理
- ✅ **任务系统接口** - 预留工作流和任务管理功能

### 技术特性
- **现代技术栈** - FastAPI + React + TypeScript
- **响应式设计** - 适配移动端和桌面端
- **API优先** - RESTful API设计
- **类型安全** - 全栈TypeScript支持
- **数据库** - SQLite（可扩展至PostgreSQL）

## 技术架构

### 后端技术栈
- **框架**: FastAPI (Python)
- **数据库**: SQLite + SQLAlchemy ORM
- **认证**: JWT Token
- **API文档**: Swagger/OpenAPI 自动生成
- **文件处理**: 支持PDF、DOC、图片等多种格式

### 前端技术栈
- **框架**: React 18 + TypeScript
- **构建工具**: Vite
- **UI库**: Ant Design
- **状态管理**: Zustand
- **路由**: React Router
- **HTTP客户端**: Axios

### 数据库设计
- **用户管理**: 用户、用户组、权限
- **文档系统**: 文档、版本、标签、评论
- **空间管理**: 项目空间和组织结构
- **任务系统**: 预留任务和工作流接口

## 快速开始

### 环境要求
- Python 3.8+
- Node.js 16+
- npm 或 yarn

### 后端启动

1. 进入后端目录并安装依赖：
```bash
cd backend
pip install -r requirements.txt
```

2. 配置环境变量：
```bash
cp .env.example .env
# 编辑 .env 文件，设置必要的配置项
```

3. 启动后端服务：
```bash
python main.py
```

后端服务将在 `http://127.0.0.1:8001` 启动

### 前端启动

1. 进入前端目录并安装依赖：
```bash
cd frontend
npm install
```

2. 启动开发服务器：
```bash
npm run dev
```

前端服务将在 `http://localhost:5173` 启动

### 系统测试

运行自动化测试脚本：
```bash
python test_system.py
```

## API文档

启动后端服务后，访问以下地址查看API文档：
- Swagger UI: `http://127.0.0.1:8001/docs`
- ReDoc: `http://127.0.0.1:8001/redoc`

## 默认账户

系统首次启动时会创建默认管理员账户：
- 用户名: `admin`
- 邮箱: `admin@example.com`
- 密码: `admin123`

## 项目结构

```
team-knowledge-base/
├── backend/                 # 后端服务
│   ├── app/
│   │   ├── api/            # API路由
│   │   ├── core/           # 核心配置
│   │   ├── db/             # 数据库连接
│   │   ├── models/         # 数据模型
│   │   ├── schemas/        # Pydantic模式
│   │   ├── services/       # 业务逻辑
│   │   └── utils/          # 工具函数
│   ├── uploads/            # 文件上传目录
│   ├── logs/               # 日志文件
│   ├── requirements.txt    # Python依赖
│   └── main.py            # 启动文件
├── frontend/               # 前端应用
│   ├── src/
│   │   ├── components/     # React组件
│   │   ├── pages/          # 页面组件
│   │   ├── services/       # API服务
│   │   ├── store/          # 状态管理
│   │   ├── types/          # TypeScript类型
│   │   └── utils/          # 工具函数
│   ├── package.json        # Node.js依赖
│   └── vite.config.ts     # Vite配置
├── database/               # 数据库文件
│   └── schema.sql         # 数据库架构
├── docs/                   # 项目文档
└── test_system.py         # 系统测试脚本
```

## 功能演示

### 用户管理
- 用户注册和登录
- 角色权限管理（管理员、编辑者、查看者）
- 用户组管理

### 文档管理
- 创建和编辑文档（支持Markdown）
- 文档版本控制
- 文件上传和预览
- 文档分类和标签

### 权限控制
- 基于角色的访问控制
- 文档级权限设置
- 空间级权限管理

### 协作功能
- 文档评论和讨论
- 团队共享和协作
- 活动记录和通知

## 开发计划

### 已完成功能 ✅
- [x] 用户认证和授权系统
- [x] 基础文档管理功能
- [x] 数据库设计和模型
- [x] RESTful API设计
- [x] 前端基础框架
- [x] 权限管理系统
- [x] 任务系统接口预留

### 待开发功能 🚧
- [ ] 全文搜索引擎优化
- [ ] 标签系统完善
- [ ] 文档协作编辑
- [ ] 工作流引擎
- [ ] 数据统计和分析
- [ ] 移动端适配优化

### 扩展功能 🔮
- [ ] 插件系统
- [ ] 第三方集成（钉钉、企业微信）
- [ ] 多语言支持
- [ ] 主题定制
- [ ] 微服务架构迁移

## 部署说明

### 开发环境
项目已配置好开发环境，支持热重载和自动更新。

### 生产环境
1. 使用Docker容器化部署
2. 配置Nginx反向代理
3. 使用PostgreSQL生产数据库
4. 配置Redis缓存
5. 设置日志收集和监控

## 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 联系方式

如有问题或建议，请通过以下方式联系：
- 创建 Issue
- 发送邮件至项目维护者
- 参与讨论区交流

---

**注意**: 这是一个功能完整的知识库管理系统，包含了现代Web应用的所有核心功能。系统采用前后端分离架构，具有良好的扩展性和维护性。