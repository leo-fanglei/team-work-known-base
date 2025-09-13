-- 团队知识库管理工具数据库设计
-- SQLite兼容设计，可扩展至PostgreSQL

-- 启用SQLite的外键约束和全文搜索
PRAGMA foreign_keys = ON;

-- 用户表
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'viewer' CHECK (role IN ('admin', 'editor', 'viewer')),
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    avatar_url VARCHAR(500),
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 用户组表
CREATE TABLE user_groups (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    created_by INTEGER REFERENCES users(id),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 用户组成员关联表
CREATE TABLE user_group_members (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    group_id INTEGER REFERENCES user_groups(id) ON DELETE CASCADE,
    role VARCHAR(20) DEFAULT 'member' CHECK (role IN ('admin', 'member')),
    joined_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, group_id)
);

-- 空间/项目表
CREATE TABLE spaces (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    key VARCHAR(20) UNIQUE NOT NULL, -- 短标识符，如 "PROJ"
    is_private BOOLEAN DEFAULT FALSE,
    creator_id INTEGER REFERENCES users(id),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 文档表
CREATE TABLE documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(255) NOT NULL,
    content TEXT,
    content_type VARCHAR(50) DEFAULT 'markdown', -- markdown, html, plain
    file_path VARCHAR(500), -- 如果是文件上传
    file_name VARCHAR(255),
    file_type VARCHAR(50),
    file_size INTEGER,
    space_id INTEGER REFERENCES spaces(id) ON DELETE CASCADE,
    creator_id INTEGER REFERENCES users(id),
    updated_by INTEGER REFERENCES users(id),
    parent_id INTEGER REFERENCES documents(id), -- 文档层级结构
    status VARCHAR(20) DEFAULT 'draft' CHECK (status IN ('draft', 'published', 'archived')),
    version INTEGER DEFAULT 1,
    view_count INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 文档版本历史表
CREATE TABLE document_versions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER REFERENCES documents(id) ON DELETE CASCADE,
    version_number INTEGER NOT NULL,
    title VARCHAR(255) NOT NULL,
    content TEXT,
    file_path VARCHAR(500),
    change_summary TEXT,
    created_by INTEGER REFERENCES users(id),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(document_id, version_number)
);

-- 标签表
CREATE TABLE tags (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) UNIQUE NOT NULL,
    description TEXT,
    color VARCHAR(7) DEFAULT '#1890ff', -- 十六进制颜色值
    created_by INTEGER REFERENCES users(id),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 文档标签关联表
CREATE TABLE document_tags (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER REFERENCES documents(id) ON DELETE CASCADE,
    tag_id INTEGER REFERENCES tags(id) ON DELETE CASCADE,
    created_by INTEGER REFERENCES users(id),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(document_id, tag_id)
);

-- 权限表
CREATE TABLE permissions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    resource_type VARCHAR(20) NOT NULL CHECK (resource_type IN ('document', 'space', 'global')),
    resource_id INTEGER, -- NULL for global permissions
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    group_id INTEGER REFERENCES user_groups(id) ON DELETE CASCADE,
    permission_type VARCHAR(20) NOT NULL CHECK (permission_type IN ('read', 'write', 'delete', 'admin')),
    granted_by INTEGER REFERENCES users(id),
    expires_at DATETIME, -- 权限过期时间，NULL表示永不过期
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT check_user_or_group CHECK ((user_id IS NOT NULL AND group_id IS NULL) OR (user_id IS NULL AND group_id IS NOT NULL))
);

-- 评论表
CREATE TABLE comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER REFERENCES documents(id) ON DELETE CASCADE,
    user_id INTEGER REFERENCES users(id),
    content TEXT NOT NULL,
    parent_id INTEGER REFERENCES comments(id), -- 回复评论
    is_resolved BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 文档收藏表
CREATE TABLE document_favorites (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    document_id INTEGER REFERENCES documents(id) ON DELETE CASCADE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, document_id)
);

-- 搜索历史表
CREATE TABLE search_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER REFERENCES users(id),
    query TEXT NOT NULL,
    filters TEXT, -- JSON格式的过滤条件
    result_count INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 系统设置表
CREATE TABLE system_settings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    key VARCHAR(100) UNIQUE NOT NULL,
    value TEXT,
    description TEXT,
    updated_by INTEGER REFERENCES users(id),
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 任务表（预留给任务系统）
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    status VARCHAR(20) DEFAULT 'todo' CHECK (status IN ('todo', 'in_progress', 'done', 'cancelled')),
    priority VARCHAR(10) DEFAULT 'medium' CHECK (priority IN ('low', 'medium', 'high', 'urgent')),
    assignee_id INTEGER REFERENCES users(id),
    creator_id INTEGER REFERENCES users(id),
    reviewer_id INTEGER REFERENCES users(id),
    document_id INTEGER REFERENCES documents(id), -- 关联文档
    space_id INTEGER REFERENCES spaces(id), -- 关联空间
    due_date DATETIME,
    completed_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 任务评论表
CREATE TABLE task_comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id INTEGER REFERENCES tasks(id) ON DELETE CASCADE,
    user_id INTEGER REFERENCES users(id),
    content TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 工作流状态表（预留）
CREATE TABLE workflow_states (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    color VARCHAR(7) DEFAULT '#1890ff',
    order_index INTEGER DEFAULT 0,
    is_initial BOOLEAN DEFAULT FALSE,
    is_final BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 工作流转换表（预留）
CREATE TABLE workflow_transitions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    from_state_id INTEGER REFERENCES workflow_states(id),
    to_state_id INTEGER REFERENCES workflow_states(id),
    name VARCHAR(100) NOT NULL,
    required_permission VARCHAR(20) DEFAULT 'write',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 创建全文搜索虚拟表（SQLite FTS5）
CREATE VIRTUAL TABLE documents_fts USING fts5(
    title,
    content,
    content='documents',
    content_rowid='id'
);

-- 全文搜索触发器
CREATE TRIGGER documents_ai AFTER INSERT ON documents BEGIN
    INSERT INTO documents_fts(rowid, title, content) VALUES (new.id, new.title, new.content);
END;

CREATE TRIGGER documents_ad AFTER DELETE ON documents BEGIN
    INSERT INTO documents_fts(documents_fts, rowid, title, content) VALUES('delete', old.id, old.title, old.content);
END;

CREATE TRIGGER documents_au AFTER UPDATE ON documents BEGIN
    INSERT INTO documents_fts(documents_fts, rowid, title, content) VALUES('delete', old.id, old.title, old.content);
    INSERT INTO documents_fts(rowid, title, content) VALUES (new.id, new.title, new.content);
END;

-- 创建索引优化查询性能
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_documents_space ON documents(space_id);
CREATE INDEX idx_documents_creator ON documents(creator_id);
CREATE INDEX idx_documents_status ON documents(status);
CREATE INDEX idx_documents_created ON documents(created_at);
CREATE INDEX idx_document_tags_document ON document_tags(document_id);
CREATE INDEX idx_document_tags_tag ON document_tags(tag_id);
CREATE INDEX idx_permissions_resource ON permissions(resource_type, resource_id);
CREATE INDEX idx_permissions_user ON permissions(user_id);
CREATE INDEX idx_permissions_group ON permissions(group_id);
CREATE INDEX idx_comments_document ON comments(document_id);
CREATE INDEX idx_tasks_assignee ON tasks(assignee_id);
CREATE INDEX idx_tasks_creator ON tasks(creator_id);
CREATE INDEX idx_tasks_status ON tasks(status);
CREATE INDEX idx_tasks_due_date ON tasks(due_date);

-- 插入初始数据
INSERT INTO system_settings (key, value, description) VALUES 
('app_name', 'Team Knowledge Base', '应用程序名称'),
('max_file_size', '10485760', '最大文件上传大小（字节）'),
('allowed_file_types', 'pdf,doc,docx,txt,md,ppt,pptx,xls,xlsx,png,jpg,jpeg,gif', '允许上传的文件类型'),
('default_space', 'General', '默认空间名称'),
('enable_comments', 'true', '是否启用评论功能'),
('enable_version_control', 'true', '是否启用版本控制'),
('search_results_per_page', '20', '搜索结果每页显示数量');

-- 插入默认管理员用户（密码：admin123）
INSERT INTO users (username, email, password_hash, role, first_name, last_name) VALUES 
('admin', 'admin@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LeP2lkkk8ZFKz3B4e', 'admin', 'Admin', 'User');

-- 插入默认空间
INSERT INTO spaces (name, description, key, creator_id) VALUES 
('General', '默认通用空间', 'GEN', 1),
('Documentation', '文档管理空间', 'DOC', 1),
('Projects', '项目管理空间', 'PROJ', 1);

-- 插入默认标签
INSERT INTO tags (name, description, color, created_by) VALUES 
('Important', '重要文档', '#ff4d4f', 1),
('Draft', '草稿文档', '#faad14', 1),
('Review', '待审核', '#1890ff', 1),
('Archived', '已归档', '#8c8c8c', 1),
('Tutorial', '教程文档', '#52c41a', 1);

-- 插入工作流状态（预留）
INSERT INTO workflow_states (name, description, color, order_index, is_initial, is_final) VALUES 
('To Do', '待处理', '#8c8c8c', 1, TRUE, FALSE),
('In Progress', '进行中', '#1890ff', 2, FALSE, FALSE),
('Review', '审核中', '#faad14', 3, FALSE, FALSE),
('Done', '已完成', '#52c41a', 4, FALSE, TRUE),
('Cancelled', '已取消', '#ff4d4f', 5, FALSE, TRUE);